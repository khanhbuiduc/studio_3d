#!/usr/bin/env python3
import argparse
import jobs
import http.client
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import time

BASE = Path(__file__).resolve().parent
OWNER = BASE / "owner-id"
USERNAME = "khanh_mac_mini_m4_bot"
APPS = {"chatgpt": "ChatGPT", "codex": "Codex", "claude": "Claude"}
HELP = """/start, /help — Xem lệnh
/ping — Kiểm tra phản hồi
/status — Xem phiên bản macOS và thời gian bot hoạt động
/apps — Xem ứng dụng AI
/open chatgpt, /open codex, /open claude — Mở ứng dụng đã cài\n""" + jobs.GUIDE


class BotError(Exception):
    pass


def token_from_keychain():
    result = subprocess.run(
        ["/usr/bin/security", "find-generic-password", "-s", "macmini_bot", "-w"],
        capture_output=True, text=True, timeout=15, check=False,
    )
    token = result.stdout.strip()
    if result.returncode or not re.fullmatch(r"[0-9]+:[A-Za-z0-9_-]+", token):
        raise BotError("Không đọc được token hợp lệ từ Keychain.")
    return token


class Telegram:
    def __init__(self, token):
        self.token = token

    def upload(self, owner, path, caption):
        boundary = secrets.token_hex(24)
        video = path.suffix == ".mp4"
        field = "video" if video else "document"
        mime = "video/mp4" if video else "application/octet-stream"
        parts = []
        for key, value in (("chat_id", owner), ("caption", caption)):
            parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{key}"\r\n\r\n{value}\r\n'.encode())
        parts.append((f'--{boundary}\r\nContent-Disposition: form-data; name="{field}"; '
                      f'filename="{path.name}"\r\nContent-Type: {mime}\r\n\r\n').encode())
        parts.extend([path.read_bytes(), f"\r\n--{boundary}--\r\n".encode()])
        return self.request("sendVideo" if video else "sendDocument", b"".join(parts),
                            f"multipart/form-data; boundary={boundary}", 180)

    def call(self, method, **arguments):
        return self.request(method, json.dumps(arguments), "application/json", 40)

    def request(self, method, payload, content_type, timeout):
        connection = http.client.HTTPSConnection("api.telegram.org", timeout=timeout)
        try:
            connection.request(
                "POST", f"/bot{self.token}/{method}", payload,
                {"Content-Type": content_type},
            )
            response = connection.getresponse()
            if method in ("sendVideo", "sendDocument") and response.status in (400, 413):
                raise jobs.studio.Problem("Upload rejected")
            if response.status != 200:
                raise BotError(f"{method}: HTTP {response.status}")
            body = json.loads(response.read())
            if not body.get("ok"):
                raise BotError(f"{method}: Telegram từ chối yêu cầu")
            return body["result"]
        except (OSError, http.client.HTTPException, ValueError):
            raise BotError(f"{method}: lỗi kết nối hoặc phản hồi") from None
        finally:
            connection.close()

    def verify(self):
        if self.call("getMe").get("username", "").lower() != USERNAME:
            raise BotError("Token thuộc một bot khác.")
        if self.call("getWebhookInfo").get("url"):
            raise BotError("Bot đang dùng webhook. Cần xử lý webhook trước khi long polling.")

    def updates(self, offset, timeout):
        return self.call("getUpdates", offset=offset, timeout=timeout,
                         allowed_updates=["message"])


def private_sender(message):
    sender = message.get("from", {})
    chat = message.get("chat", {})
    sender_id = sender.get("id")
    if (chat.get("type") == "private" and type(sender_id) is int
            and sender_id > 0 and chat.get("id") == sender_id
            and not sender.get("is_bot")):
        return sender_id
    return None


def app_path(key):
    name = APPS[key] + ".app"
    for directory in (Path("/Applications"), Path.home() / "Applications"):
        candidate = directory / name
        if candidate.is_dir():
            return candidate
    return None


def reply(message, owner, started):
    if private_sender(message) != owner:
        return None
    command, _, argument = message.get("text", "").strip().partition(" ")
    command, _, mention = command.lower().partition("@")
    if mention and mention != USERNAME:
        return None
    if command in ("/start", "/help"):
        return HELP
    if command == "/ping":
        return "Pong"
    if command == "/status":
        version = subprocess.check_output(
            ["/usr/bin/sw_vers", "-productVersion"], text=True, timeout=5,
        ).strip()
        return f"Mac mini M4 · macOS {version}\nBot đã chạy {int(time.monotonic() - started)} giây."
    if command == "/apps":
        return "\n".join(
            f"{name}: {'đã cài' if app_path(key) else 'chưa tìm thấy ứng dụng'}"
            for key, name in APPS.items()
        )
    if command == "/open":
        key = argument.strip().lower()
        if key not in APPS:
            return "Dùng /open chatgpt, /open codex hoặc /open claude."
        path = app_path(key)
        if path is None:
            return f"Chưa tìm thấy ứng dụng {APPS[key]}."
        result = subprocess.run(
            ["/usr/bin/open", "-a", str(path)], capture_output=True, timeout=10,
        )
        return (f"Đã gửi yêu cầu mở {APPS[key]}." if result.returncode == 0
                else f"macOS không mở được {APPS[key]}.")
    return None


def save_owner(owner):
    if owner <= 0:
        raise BotError("Telegram user ID phải là số nguyên dương.")
    try:
        fd = os.open(OWNER, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w") as file:
            file.write(f"{owner}\n")
    except FileExistsError:
        raise BotError("Đã có tài khoản được cấu hình.") from None


def pair(api):
    if OWNER.exists():
        raise BotError("Đã có tài khoản được cấu hình.")
    code = secrets.token_urlsafe(18)
    print(f"Gửi /pair {code} cho @{USERNAME} trong vòng 5 phút.", flush=True)
    expires = time.monotonic() + 300
    offset = 0
    while time.monotonic() < expires:
        for update in api.updates(offset, 10):
            offset = update["update_id"] + 1
            message = update.get("message", {})
            owner = private_sender(message)
            if (time.monotonic() < expires and owner
                    and message.get("text", "") == "/pair " + code):
                save_owner(owner)
                print("Đã ghép tài khoản.", flush=True)
                return
    raise BotError("Mã ghép cặp đã hết hạn.")


def run(api, owner):
    started = time.monotonic()
    jobs.serve(api, owner, private_sender, lambda msg: reply(msg, owner, started), BotError)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["verify", "pair", "run"])
    action = parser.parse_args().action
    try:
        if action == "run":
            if not OWNER.is_file():
                raise BotError("Chưa cấu hình tài khoản Telegram.")
            owner = int(OWNER.read_text().strip())
            if owner <= 0:
                raise BotError("Telegram user ID phải là số nguyên dương.")
        api = Telegram(token_from_keychain())
        api.verify()
        print(f"Đã xác thực @{USERNAME}.", flush=True)
        if action == "pair":
            pair(api)
        elif action == "run":
            run(api, owner)
        return 0
    except BotError as error:
        print(error, flush=True)
    except (OSError, ValueError, subprocess.SubprocessError):
        print("Lỗi khi chạy bot. Kiểm tra cấu hình và quyền macOS.", flush=True)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
