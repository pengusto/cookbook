"""Read-only macOS inventory and local watchlist maintenance. Python 3.9+."""
import argparse
import getpass
import json
import os
from pathlib import Path
import platform
import plistlib
import re
import shutil
import subprocess
import sys
import tempfile
from xml.parsers.expat import ExpatError

ROOT = Path.home() / ".config" / "cookbook" / "macos"
FIELDS = ("always_check", "protected", "exclude", "update_last")
DEFAULT = {"devices": {"local": {}}}


def profile(data, key):
    device = data["devices"][key]
    if set(device) - set(FIELDS) - {"ssh", "host", "user"}:
        raise ValueError("Unknown device option")
    for field in ("ssh", "host", "user"):
        if field in device and not re.fullmatch(r"[a-zA-Z0-9][\w.-]*", device[field]):
            raise ValueError("Invalid " + field)
    if "ssh" in device and not {"host", "user"} <= device.keys():
        raise ValueError("Remote profiles require host and user")
    result = dict(device)
    for field in FIELDS:
        values = []
        for source in (data, device):
            items = source.get(field, [])
            if not isinstance(items, list) or not all(isinstance(x, str) and x.strip() for x in items):
                raise ValueError("Invalid " + field)
            values.extend(items)
        result[field] = sorted(set(values))
    return result


def edit(data, target, action, name):
    dest = data if target == "all" else data["devices"][target]
    field = {"add": "always_check", "exclude": "exclude"}[action]
    if not name.strip():
        raise ValueError("Empty name")
    if name not in dest.setdefault(field, []):
        dest[field].append(name)
    ROOT.mkdir(mode=0o700, parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", dir=ROOT, delete=False) as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.replace(f.name, ROOT / "config.json")


def scan():
    if sys.platform != "darwin":
        raise ValueError("macOS required")
    home = Path.home()
    apps = []
    errors = []
    for base in (Path("/Applications"), home / "Applications"):
        if not base.is_dir():
            continue
        for app in sorted(base.glob("*.app")):
            plist = app / "Contents/Info.plist"
            try:
                if not plist.exists() and (app / "WrappedBundle/Info.plist").is_file():
                    plist = app / "WrappedBundle/Info.plist"
                info = plistlib.loads(plist.read_bytes())
            except (OSError, ValueError, plistlib.InvalidFileException, ExpatError):
                result = subprocess.run(["/usr/bin/plutil", "-convert", "binary1", "-o", "-",
                                         str(plist)], capture_output=True)
                if result.returncode:
                    errors.append(str(app))
                    info = {}
                else:
                    info = plistlib.loads(result.stdout)
            apps.append(dict(path=str(app), name=app.stem, bundle=info.get("CFBundleIdentifier"),
                             version=info.get("CFBundleShortVersionString") or info.get("CFBundleVersion"),
                             store=os.path.exists(app / "Contents/_MASReceipt/receipt")))
    paths = os.get_exec_path() + ["/opt/homebrew/bin", "/usr/local/bin"]
    paths += [str(home / p) for p in (".local/bin", ".bun/bin", ".opencode/bin", ".cargo/bin")]
    paths.extend(str(p) for p in home.glob(".nvm/versions/node/*/bin"))
    binaries = {}
    for folder in dict.fromkeys(paths):
        path = Path(folder)
        if not path.is_absolute() or not path.is_dir() or folder.startswith(("/usr/bin", "/bin", "/sbin", "/usr/sbin")):
            continue
        try:
            for exe in path.iterdir():
                if exe.is_file() and os.access(exe, os.X_OK):
                    binaries.setdefault(exe.name, []).append(str(exe))
        except OSError:
            errors.append(folder)
    return dict(host=platform.node().split(".")[0], user=getpass.getuser(), apps=apps,
                binaries=binaries, unreadable=errors, free_gib=shutil.disk_usage(home).free >> 30)


def inventory(device):
    if "ssh" not in device:
        return scan()
    run = subprocess.run(["ssh", "-oBatchMode=yes", "-oConnectTimeout=8", "-oStrictHostKeyChecking=yes",
                          device["ssh"], "python3 -B -"], input=Path(__file__).read_text(),
                         capture_output=True, text=True, timeout=60)
    if run.returncode:
        raise ValueError(f"SSH inventory failed ({run.returncode}). Check connectivity, host key and Python.")
    return json.loads(run.stdout)


def summarize(device, report, skip):
    for field in ("host", "user"):
        if field in device and device[field].casefold() != report[field].casefold():
            raise ValueError("Wrong " + field)
    apps = report["apps"]
    names = set(report["binaries"])
    names.update(a["name"] for a in apps)
    blocked = {x.casefold() for x in device["protected"] + device["exclude"] + skip}
    last = {x.casefold() for x in device["update_last"]}
    def status(name):
        key = name.casefold()
        if key in blocked:
            return "skip"
        if name not in names:
            return "missing"
        return "last" if key in last else "review"
    watch = {name: status(name) for name in device["always_check"]}
    return dict(host=report["host"], user=report["user"], free_gib=report["free_gib"],
                apps=len(apps), watch=watch, blocked=sorted(blocked), last=sorted(last),
                unreadable=report["unreadable"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", nargs="?", default="check", choices=["check", "add", "exclude"])
    parser.add_argument("name", nargs="?")
    parser.add_argument("--device", default="all")
    parser.add_argument("--skip", action="append", default=[])
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    file = ROOT / "config.json"
    data = json.loads(file.read_text()) if file.exists() else DEFAULT
    if (set(data) - set(FIELDS) - {"devices"} or not data["devices"]
            or "all" in data["devices"] or args.device != "all" and args.device not in data["devices"]):
        parser.error("Invalid profile")
    keys = list(data["devices"]) if args.device == "all" else [args.device]
    for key in keys:
        profile(data, key)
    if args.action != "check":
        if not args.name or args.skip or args.full:
            parser.error("Specify one name for add/exclude")
        edit(data, args.device, args.action, args.name)
        return
    if args.name:
        parser.error("Select a device with --device")
    failed = False
    for key in keys:
        try:
            device = profile(data, key)
            report = inventory(device)
            result = summarize(device, report, args.skip)
            if args.full:
                result["inventory"] = report
            failed |= "missing" in result["watch"].values() or bool(result["unreadable"])
        except (OSError, ValueError, subprocess.SubprocessError) as e:
            result = {"unverified": type(e).__name__, "reason": str(e)[:160]}
            failed = True
        print(json.dumps({key: result}, ensure_ascii=False))
    return int(failed)


if __name__ == "__main__":
    if sys.argv[0] == "-":
        print(json.dumps(scan()))
    else:
        sys.exit(main())
