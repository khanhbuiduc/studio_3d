from pathlib import Path
import plistlib

base = Path(__file__).resolve().parent
label = "local.macmini.telegram-bot"
config = {
    "Label": label,
    "ProgramArguments": ["/usr/bin/python3", "-B", str(base / "bot.py"), "run"],
    "RunAtLoad": True,
    "KeepAlive": True,
    "LimitLoadToSessionType": "Aqua",
    "ThrottleInterval": 30,
    "StandardOutPath": str(base / "bot.log"),
    "StandardErrorPath": str(base / "bot.log"),
    "Umask": 0o077,
}
with (base / (label + ".plist")).open("wb") as stream:
    plistlib.dump(config, stream)
