"""Persistent publication queue for full-resolution videos and Codex quota alerts."""
import hashlib
import json
import os
from pathlib import Path
import re
import select
import subprocess
import time

import studio_remote as studio

BASE = Path(__file__).resolve().parent
DRIVE_CONFIG = BASE / "drive.conf"
FOLDER = BASE / "drive-folder"
RCLONE = "/opt/homebrew/bin/rclone"


def initialize(db):
    db.executescript("""
        CREATE TABLE IF NOT EXISTS uploads (
            job INTEGER, name TEXT, source TEXT, attempts INTEGER DEFAULT 0,
            retry_at INTEGER DEFAULT 0, url TEXT, PRIMARY KEY(job,name));
        CREATE TABLE IF NOT EXISTS quotas (
            kind TEXT PRIMARY KEY, remaining INTEGER, reset INTEGER,
            checked INTEGER, alerted INTEGER);
    """)


def enqueue(db, job, files):
    for name, path in files:
        relative = path.resolve().relative_to((studio.ROOT / ".work").resolve())
        db.execute("INSERT OR IGNORE INTO uploads(job,name,source) VALUES(?,?,?)",
                   (job, name, str(relative)))


def rclone(*args):
    folder = FOLDER.read_text().strip()
    if not re.fullmatch(r"[A-Za-z0-9_-]+", folder):
        raise ValueError("Drive folder")
    command = [RCLONE, "--config", str(DRIVE_CONFIG), "--password-command",
               "/usr/bin/security find-generic-password -s studio-telegram-rclone -w",
               "--drive-root-folder-id", folder, "--retries", "2", "--low-level-retries", "3",
               "--ask-password=false", *args]
    return subprocess.run(command, stdin=subprocess.DEVNULL, capture_output=True,
                          check=True, timeout=3600).stdout


def upload(row):
    root = (studio.ROOT / ".work").resolve()
    path = (root / row["source"]).resolve()
    if root not in path.parents or path.suffix != ".mp4" or not path.stat().st_size:
        raise ValueError("Video path")
    if not re.fullmatch(r"[a-zA-Z0-9_-]+\.mp4", row["name"]):
        raise ValueError("Video name")
    remote = f"studio:phim-{row['job']}/{row['name']}"
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    subprocess.run([str(studio.ROOT / ".runtime/bin/ffmpeg"), "-v", "error", "-xerror",
                    "-nostdin", "-i", str(path), "-map", "0:v:0", "-map", "0:a:0",
                    "-f", "null", "-"], check=True, capture_output=True, timeout=1800)
    rclone("copyto", str(path), remote, "--immutable", "--checksum")
    obj = json.loads(rclone("lsjson", remote, "--stat", "--hash", "--hash-type", "SHA-256"))
    if obj.get("Size") != path.stat().st_size or obj.get("Hashes", {}).get("sha256") != digest.hexdigest():
        raise ValueError("Drive checksum")
    if not re.fullmatch(r"[a-zA-Z0-9_-]+", obj["ID"]):
        raise ValueError("Drive ID")
    return f"https://drive.google.com/file/d/{obj['ID']}/view"


def publish_next(db, send):
    row = db.execute("""SELECT * FROM uploads WHERE url IS NULL AND retry_at<=?
                        ORDER BY retry_at,job,rowid LIMIT 1""", (time.time(),)).fetchone()
    if not row:
        return False
    job, name = row["job"], row["name"]
    try:
        url = upload(row)
    except Exception as error:
        print("Drive", job, type(error).__name__, flush=True)
        attempts = row["attempts"] + 1
        retry = int(time.time()) + min(3600, 30 * 2**min(7, attempts-1))
        with db:
            db.execute("UPDATE uploads SET attempts=?,retry_at=? WHERE job=? AND name=?",
                       (attempts, retry, job, name))
            if attempts in (1, 6, 24):
                send(db, f"#{job} · {name} đang chờ Google Drive. Bot sẽ tự thử lại.", job)
    else:
        with db:
            db.execute("UPDATE uploads SET url=? WHERE job=? AND name=?", (url, job, name))
            send(db, f"#{job} · Google Drive · {name}\n{url}", job)
    return True


def read_limits(binary):
    with subprocess.Popen([binary, "app-server"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, bufsize=0, start_new_session=True) as proc:
        deadline = time.monotonic() + 30
        buffer = b""

        def request(method, params, number=None):
            nonlocal buffer
            message = {"method": method, "params": params}
            if number is not None:
                message["id"] = number
            proc.stdin.write(json.dumps(message).encode() + b"\n")
            while number is not None:
                if b"\n" not in buffer:
                    remaining = deadline - time.monotonic()
                    if remaining <= 0 or not select.select([proc.stdout], [], [], remaining)[0]:
                        raise TimeoutError
                    data = os.read(proc.stdout.fileno(), 65536)
                    if not data:
                        raise EOFError
                    buffer += data
                    continue
                line, buffer = buffer.split(b"\n", 1)
                response = json.loads(line)
                if response.get("id") == number:
                    return response["result"]

        try:
            request("initialize", {"clientInfo": {"name": "studio_monitor", "version": "1.0"}}, 1)
            request("initialized", {})
            return request("account/rateLimits/read", {}, 2)["rateLimits"]
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                proc.kill()


def format_limit(kind, remaining, reset):
    when = time.strftime("%d/%m %H:%M", time.localtime(reset)) if reset else "chưa rõ"
    return f"Codex {kind} còn {remaining}% · Đặt lại {when} theo giờ Mac"


def update_limits(db, limits, send):
    now = int(time.time())
    with db:
        for key, kind in (("primary", "phiên"), ("secondary", "tuần")):
            window = limits.get(key)
            if not window:
                continue
            remaining = max(0, 100 - window["usedPercent"])
            reset = window.get("resetsAt")
            previous = db.execute("SELECT reset,alerted FROM quotas WHERE kind=?", (kind,)).fetchone()
            alerted = bool(previous and previous[1] and previous[0] == reset)
            if remaining <= 5 and not alerted:
                send(db, "⚠️ " + format_limit(kind, remaining, reset))
            db.execute("INSERT OR REPLACE INTO quotas VALUES(?,?,?,?,?)",
                       (kind, remaining, reset, now, int(remaining <= 5)))


def monitor(db, binary, send):
    try:
        update_limits(db, read_limits(binary), send)
    except Exception as error:
        print("Quota", type(error).__name__, flush=True)
    time.sleep(300)
    return True
