"""Owner-only Studio actions. All paths and executable names are selected locally."""
import json
import math
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import tempfile
import time

ROOT = Path.home() / "Library/Application Support/MacMiniTelegramBot/Studio"
WORK = ROOT / ".work" / "telegram"
PROJECTS = ROOT / "projects"
PYTHON = ROOT / ".venv/bin/python"
VIDEO = {
    "v1": "render/Ve-kip-don-Tet.mp4",
    "v2": "V2/render/Ve-kip-don-Tet-V2.mp4",
    "v3": "V3/render/V3-mobile.mp4",
    "v4": "V4/render/Doc-thu-V4.mp4",
    **{f"p{i}": f"V3/parts/0{i}.mp4" for i in range(1, 8)},
}
GUIDE = """STUDIO 3D · Mac mini
Video mới tự lưu lên Drive. /links 4 xem liên kết. /quota xem hạn mức Codex.
Nhắn “Làm phim Nam tìm mẹ ở công viên” để tự chia cảnh và dựng MP4. Ý tưởng được gửi tới Codex.
/make Nam tìm mẹ ở công viên — Tự đặt tên và dựng
/variant demo demoHD 1080 Trúc Ly — Bản mới, chọn 270/540/720/1080 và giọng hoặc silent
/subtitles v3 — Phụ đề v3 hoặc v4
/films — Danh sách dự án
/idea tet An về nhà gặp mẹ — Gửi ý tưởng đến Codex để tạo kịch bản, rồi duyệt bằng /render tet
/film tet2 Con về rồi! | Mẹ chờ con. — Tạo và dựng từ lời thoại, mỗi dấu | chia cảnh
/new demo — Sao chép mẫu welcome
/story demo — Xem JSON
/save demo2 {…} — Lưu JSON thành dự án mới
/edit demo demo3 1 Xin chào! — Đổi lời cảnh 1 sang bản mới
/validate demo — Kiểm tra
/scene demo — Xuất Blender
/render demo — Dựng và nhận MP4
/render demo silent — Bỏ lời đọc
/voices — Danh sách giọng
/speak Hải Đăng | Xin chào — Nhận WAV
/assets — Nhân vật, bối cảnh, động tác, âm thanh
/watch v3 — Xem v1, v2, v3, v4 hoặc p1 đến p7
/build v1 — Dựng lại trên bản sao, cần xác nhận
/build v3 p2 — Dựng phần 2
/build v2 voice — Tạo lại lời và dựng V1, V2 hoặc V4
/doctor — Kiểm tra môi trường và giọng
/verify — Kiểm thử Blender
/audit — Kiểm tra V3
/result 12 — Gửi lại tệp của việc 12
/status 12 · /jobs · /cancel 12 · /pause · /resume
Tên dự án dùng chữ không dấu, số, _ và -. Bản nặng được thu nhỏ khi gửi."""
COMMANDS = set(re.findall(r"^/(\w+)", GUIDE, re.M)) - {"status"}
NAMES = re.compile(r"[a-zA-Z0-9_-]{1,48}")
MAX_UPLOAD = 45_000_000


class Problem(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Problem(message)


def project(name):
    require(NAMES.fullmatch(name), "Tên dự án không hợp lệ. Xem /studio.")
    path = PROJECTS / name
    require(not path.is_symlink() and not (path / "story.json").is_symlink(), "Đường dẫn không hợp lệ.")
    return path


def read_story(name):
    path = project(name) / "story.json"
    require(path.is_file(), "Chưa có dự án này. Xem /films.")
    return json.loads(path.read_text())


def limits(plan):
    require(isinstance(plan, dict) and plan.get("fps") in (15, 30), "Cần fps 15 hoặc 30.")
    shots = plan.get("shots")
    require(isinstance(shots, list) and 1 <= len(shots) <= 40, "Cần 1–40 cảnh.")
    for shot in shots:
        require(isinstance(shot, dict) and type(shot.get("frames")) is int and shot["frames"] > 0,
                "Số khung cảnh không hợp lệ.")
        require(isinstance(shot.get("text", ""), str) and len(shot.get("text", "")) <= 120,
                "Tối đa 120 ký tự mỗi câu.")
        require(isinstance(shot.get("actors"), list) and len(shot["actors"]) <= 10,
                "Tối đa 10 nhân vật mỗi cảnh.")
    require(sum(s["frames"] for s in shots) <= 180 * plan["fps"], "Tối đa 180 giây mỗi phim mới.")


def storyboard(lines):
    plan = read_story("welcome")
    shots = []
    for i, line in enumerate(lines):
        if isinstance(line, str):
            line = {"text": line.strip()}
        require(isinstance(line, dict), "Sai cấu trúc cảnh.")
        shot = dict(plan["shots"][min(i, 1)])
        text = line.get("text")
        require(isinstance(text, str) and 0 < len(text.strip()) <= 45, "Mỗi câu cần 1–45 ký tự.")
        shot.update(text=text, frames=max(60, math.ceil(len(text.split()) * 6 + 25)),
                    set=line.get("set", shot["set"]), effects=[])
        if "actor" in line:
            shot["actors"] = [{"id": line["actor"], "motion": line.get("motion", "wave"),
                               "at": [0, 0, 0], "mood": 0.5}]
        shots.append(shot)
    plan["shots"] = shots
    return plan


def execute(row, cancelled, progress, brainstorm, outputs=None):
    cmd, _, args = row["prompt"].partition(" ")
    name, _, rest = args.strip().partition(" ")
    WORK.mkdir(parents=True, exist_ok=True)
    dest = Path(tempfile.mkdtemp(prefix=f"{row['id']}-", dir=WORK))
    deadline = time.monotonic() + (10800 if cmd == "/build" else 1800)
    env = dict(HOME=str(Path.home()), PATH=f"{ROOT}/.runtime/bin:/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin",
               LANG="en_US.UTF-8", PYTHONNOUSERSITE="1", HF_HUB_OFFLINE="1",
               HF_HOME=str(ROOT / "models/cache"), HF_HUB_CACHE=str(ROOT / "models/cache/hub"),
               FF=str(ROOT / ".runtime/bin/ffmpeg"), FFMPEG=str(ROOT / ".runtime/bin/ffmpeg"))

    def run(*argv, cwd=ROOT):
        require(not cancelled(), "Đã hủy.")
        log = dest / "run.log"
        with log.open("wb") as out, subprocess.Popen(
                argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=out,
                stderr=subprocess.STDOUT, start_new_session=True) as proc:
            report_at = time.monotonic() + 60
            try:
                while proc.poll() is None:
                    if time.monotonic() >= deadline:
                        raise TimeoutError
                    require(not cancelled(), "Đã hủy.")
                    if time.monotonic() >= report_at:
                        progress(f"{cmd} · Đã chạy {int((time.time() - row['created']) / 60)} phút kể từ khi nhận việc.")
                        report_at = time.monotonic() + 120
                    time.sleep(0.4)
            finally:
                if proc.poll() is None:
                    try:
                        os.killpg(proc.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
        output = log.read_text(errors="replace").replace(str(ROOT), "Studio")
        if proc.returncode:
            reason = next((s for s in reversed(output.splitlines()) if s.startswith("ValueError:")), "")
            raise Problem(reason[:220] or f"Lỗi {Path(argv[0]).name} ({proc.returncode}). Nhật ký {dest.name}/run.log")
        return output

    def save(plan):
        limits(plan)
        path = project(name)
        require(not path.exists(), "Tên đã có. Chọn tên mới để giữ bản cũ.")
        payload = json.dumps(plan, ensure_ascii=False, indent=2)
        draft = dest / "draft"
        draft.mkdir()
        (draft / "story.json").write_text(payload)
        run(PYTHON, "-c", "import json,sys;from tools.project import validate;validate(json.load(open(sys.argv[1])))",
            draft / "story.json")
        require(not cancelled(), "Đã hủy.")
        draft.rename(path)

    def attach(path, message):
        require(path.is_file() and not path.is_symlink() and ROOT in path.resolve().parents, "Thiếu tệp kết quả.")
        if path.stat().st_size > MAX_UPLOAD and path.suffix == ".mp4":
            progress("Đang tạo MP4 gọn để gửi Telegram.")
            mobile = dest / "mobile.mp4"
            run(env["FF"], "-v", "error", "-i", path, "-vf", "scale=540:-2", "-c:v", "libx264",
                "-preset", "veryfast", "-b:v", "1200k", "-c:a", "aac", "-b:a", "96k", mobile)
            path = mobile
            message += " · Bản thu nhỏ"
        if path.stat().st_size > MAX_UPLOAD:
            return message + " · Tệp lớn, xem trên Mac tại " + str(path.relative_to(ROOT)), None
        target = dest / ("studio-" + str(row["job"]) + path.suffix)
        shutil.copyfile(path, target)
        return message, str(target.relative_to(WORK))

    if cmd == "/films":
        names = sorted(p.parent.name for p in PROJECTS.glob("*/story.json") if NAMES.fullmatch(p.parent.name))
        return "Dự án: " + ", ".join(names) + "\nPhim có sẵn: v1 v2 v3 v4 · p1–p7", None
    if cmd == "/subtitles":
        tracks = {"v3": "V3/render/Loi-ke.srt", "v4": "V4/render/V4.srt"}
        require(name in tracks, "Dùng /subtitles v3 hoặc /subtitles v4.")
        return attach(ROOT / tracks[name], "Phụ đề " + name)
    if cmd == "/watch":
        require(name in VIDEO, "Dùng /watch v1, v2, v3, v4 hoặc p1–p7.")
        return attach(ROOT / VIDEO[name], name.upper())
    if cmd == "/voices":
        result = run(PYTHON, "-c", "from vieneu import Vieneu;print(' · '.join(k for _,k in Vieneu(backend='onnx').list_preset_voices()))")
        return result.strip().splitlines()[-1], None
    if cmd == "/speak":
        voice, _, text = args.partition("|")
        require(0 < len(text.strip()) <= 300, "Dùng /speak Hải Đăng | Lời thoại tối đa 300 ký tự.")
        wav = dest / "voice.wav"
        run("./studio", "speak", text.strip(), wav, "--voice", voice.strip())
        return attach(wav, "Lời đọc · " + voice.strip())
    if cmd in ("/doctor", "/assets", "/verify", "/audit"):
        commands = {"/doctor": ["./studio", "doctor", "--check-hashes"], "/assets": ["./studio", "assets"],
                    "/verify": ["bash", "verify.sh"], "/audit": ["bash", "V3/check.sh", "--outputs-only"]}
        result = run(*commands[cmd])
        if cmd == "/doctor":
            result = "\n".join(s for s in result.splitlines() if s.startswith("OK "))
        return result.strip()[-1600:], None
    if cmd == "/build":
        require(shutil.disk_usage(WORK).free > 12 * 1024**3, "Cần tối thiểu 12 GiB trống.")
        require(valid_build(args), "Xem cú pháp /build trong /studio.")
        copy = dest / "build"
        copy.mkdir()
        for item in ("config", ".runtime", ".venv", "models", "assets", "engine"):
            (copy / item).symlink_to(ROOT / item)
        items = ["run.sh", "src", "audio", "scene"] if name == "v1" else [name.upper()]
        for item in items:
            run("/bin/cp", "-cR", ROOT / item, copy)
        progress("Đang dựng bản riêng " + args)
        if name == "v3":
            if rest:
                part = rest[1]
                directory = copy / "V3"
                run("bash", "src/resume.sh", part, cwd=directory)
                if part == "7":
                    run("bash", "src/clean.sh", cwd=directory)
                run(PYTHON, "src/film.py", part, cwd=directory)
                name = rest
            else:
                run("bash", "V3/rebuild.sh", cwd=copy)
        else:
            script = "run.sh" if name == "v1" else f"{name.upper()}/run.sh"
            if rest == "voice":
                run("bash", script, "voice", cwd=copy)
            if name != "v4" or not rest:
                run("bash", script, "build", cwd=copy)
        # Only discard generated intermediate frames belonging to this isolated build.
        frame_dir = copy / ("." if name == "v1" else args.split()[0].upper()) / "frames"
        if frame_dir.is_dir() and not frame_dir.is_symlink():
            shutil.rmtree(frame_dir)
        if outputs is not None:
            if args == "v3":
                outputs.append(("v3.mp4", copy / "V3/render/Nguoi-cuoi-cung-ban-om-V3.mp4"))
                outputs.extend((f"part-{n}.mp4", copy / VIDEO[f"p{n}"]) for n in range(1, 8))
                outputs.append(("mobile.mp4", copy / VIDEO["v3"]))
            else:
                outputs.append((name + ".mp4", copy / VIDEO[name]))
        return attach(copy / VIDEO[name], f"Bản dựng {args} · .work/telegram/{dest.name}/build")
    if cmd == "/make":
        name, rest = f"phim-{row['job']}", args.strip()
    project(name)
    if cmd == "/story":
        return json.dumps(read_story(name), ensure_ascii=False, separators=(",", ":")), None
    if cmd in ("/new", "/save", "/edit", "/film", "/idea", "/make", "/variant"):
        if cmd not in ("/edit", "/variant"):
            require(not project(name).exists(), "Tên đã có. Hãy chọn tên mới.")
        if cmd == "/new":
            plan = read_story("welcome")
        elif cmd == "/save":
            plan = json.loads(rest)
        elif cmd == "/variant":
            source, name, width, voice = args.split(maxsplit=3)
            plan = read_story(source)
            plan["width"] = int(width)
            for shot in plan["shots"]:
                if voice == "silent":
                    shot.pop("voice", None)
                elif shot.get("text"):
                    shot["voice"] = voice
        elif cmd == "/edit":
            source, name, index, line = args.split(maxsplit=3)
            plan = read_story(source)
            require(index.isdigit() and 1 <= int(index) <= len(plan["shots"]), "Sai số cảnh.")
            shot = plan["shots"][int(index)-1]
            shot["text"] = line
            shot["frames"] = max(shot["frames"], int(plan["fps"] * (1.5 + len(line.split()) * .4)))
        elif cmd in ("/idea", "/make"):
            require(rest, "Dùng /idea ten-phim ý tưởng của bạn.")
            progress("Codex đang chia cảnh từ ý tưởng.")
            plan = storyboard(brainstorm(rest))
        else:
            plan = storyboard(rest.split("|"))
        save(plan)
        if cmd not in ("/film", "/make"):
            summary = "\n".join(f"{i}. {s['set']} · {s.get('text','')}" for i,s in enumerate(plan["shots"], 1))
            return f"Đã tạo {name}\n{summary}\nDựng bằng /render {name}", None
        cmd, rest = "/render", ""
    plan = read_story(name)
    limits(plan)
    require(shutil.disk_usage(WORK).free > 2 * 1024**3 or cmd == "/validate", "Cần 2 GiB trống.")
    require(cmd in ("/validate", "/scene", "/render") and rest in ("", "silent"), "Xem /studio.")
    progress(f"{name} · {len(plan['shots'])} cảnh · {sum(s['frames'] for s in plan['shots'])} khung")
    output = run("./studio", cmd[1:], name, *(["--no-voice"] if rest else []))
    if cmd == "/validate":
        return output.strip(), None
    folder = next(s.split("Thư mục: Studio/", 1)[1] for s in output.splitlines() if s.startswith("Thư mục: Studio/"))
    filename = "scene.blend" if cmd == "/scene" else "preview.mp4"
    if outputs is not None and cmd == "/render":
        outputs.append(("preview.mp4", ROOT / folder / filename))
    return attach(ROOT / folder / filename, f"{name} · {folder}/{filename}")


def valid_build(args):
    return bool(re.fullmatch(r"(?:v[124](?: voice)?|v3(?: p[1-7])?)", args))
