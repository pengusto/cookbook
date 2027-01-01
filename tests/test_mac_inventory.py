import json
from pathlib import Path
import runpy
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "skills/rotate-the-stack/scripts/macos.py"
M = runpy.run_path(str(SCRIPT))


class Inventory(unittest.TestCase):
    def test_bare_invocation_discovers_profiles_without_writes(self):
        main = M["main"]
        with tempfile.TemporaryDirectory() as tmp, patch.dict(main.__globals__, ROOT=Path(tmp)), \
             patch("sys.argv", ["macos.py"]), patch("builtins.print"), \
             patch.dict(main.__globals__, inventory=unittest.mock.Mock()) as env:
            inventory = env["inventory"]
            inventory.return_value = dict(host="test", user="me", apps=[], binaries={}, free_gib=10, unreadable=[])
            self.assertEqual(main(), 0)
            self.assertEqual(inventory.call_count, 1)
            self.assertEqual(list(Path(tmp).iterdir()), [])
            inventory.reset_mock()
            file = Path(tmp)/"config.json"
            original = json.dumps({"devices":{"a":{}, "b":{"ssh":"test","host":"test","user":"me"}}})
            file.write_text(original)
            self.assertEqual(main(), 0)
            self.assertEqual(inventory.call_count, 2)
            self.assertEqual(inventory.call_args.args[0]["ssh"], "test")
            self.assertEqual(file.read_text(), original)

    def test_preview_precedes_updates(self):
        skill = SCRIPT.parents[1]
        for file in ("SKILL.md", "macos.md"):
            self.assertIn("Wait for explicit approval of the displayed plan", (skill / file).read_text())
        guide = (skill / "macos.md").read_text()
        self.assertIn("installed → target version", guide)
        self.assertIn("Explicit `check` ends after the report", guide)

    def test_priority_and_missing(self):
        data = {"devices": {"lab": {"protected": ["Dev"], "update_last": ["proxy"]}},
                "always_check": ["Dev", "proxy", "Foo", "foo", "extra"]}
        device = M["profile"](data, "lab")
        report = dict(host="test", user="me", apps=[{"name":"Foo"}],
                      binaries={"Dev": [], "proxy": [], "extra": []}, free_gib=10, unreadable=[])
        self.assertEqual(M["summarize"](device, report, ["extra"])["watch"],
                         {"Dev":"skip", "proxy":"last", "Foo":"review", "foo":"missing", "extra":"skip"})
        self.assertNotIn("extra", device["exclude"])
        with self.assertRaises(ValueError):
            M["summarize"](dict(device, host="other"), report, [])

    def test_ssh_guard(self):
        device = {"ssh":"lab", "user":"operator", "host":"remote"}
        with patch("subprocess.run") as run:
            run.return_value.returncode = 0
            run.return_value.stdout = json.dumps({"host":"remote","user":"operator"})
            self.assertEqual(M["inventory"](device)["host"], "remote")
            args, kwargs = run.call_args
            self.assertEqual(args[0][-2:], ["lab", "python3 -B -"])
            self.assertIn("-oStrictHostKeyChecking=yes", args[0])
            self.assertEqual(kwargs["input"], SCRIPT.read_text())
            run.return_value.returncode = 255
            with self.assertRaisesRegex(ValueError, "SSH inventory failed"):
                M["inventory"](device)
        for alias in ("-oProxyCommand=bad", "lab;echo"):
            with self.assertRaises(ValueError):
                M["profile"]({"devices":{"lab":{"ssh":alias,"host":"lab","user":"me"}}}, "lab")

    def test_private_edits(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = {"devices":{"a":{}, "b":{}}}
            edit = M["edit"]
            with patch.dict(edit.__globals__, ROOT=Path(tmp)):
                for _ in range(2):
                    edit(data, "a", "add", "Example")
                edit(data, "all", "exclude", "Other")
            f = Path(tmp)/"config.json"
            self.assertEqual(f.stat().st_mode & 0o777, 0o600)
            self.assertEqual(json.loads(f.read_text())["devices"], {"a":{"always_check":["Example"]},"b":{}})

    def test_bad_plist_isolated(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)/"Applications"
            for name in ("Bad", "Good"):
                p = base/(name+".app")/("WrappedBundle" if name == "Good" else "Contents")
                p.mkdir(parents=True)
                (p/"Info.plist").write_bytes(b'<?xml version="1.0"?><plist><&' if name=="Bad"
                                              else M["plistlib"].dumps({"CFBundleVersion":"1"}))
            scan = M["scan"]
            with patch.object(Path, "home", return_value=Path(tmp)), patch("sys.platform","darwin"), \
                 patch.object(Path, "glob", return_value=list(base.glob("*.app"))), \
                 patch("subprocess.run") as run:
                run.return_value.returncode = 1
                result = scan()
            self.assertIn(str(base/"Bad.app"), result["unreadable"])
            self.assertTrue(any(a["version"]=="1" for a in result["apps"]))
            with patch.object(Path, "home", return_value=Path(tmp)), patch("sys.platform","darwin"), \
                 patch.object(Path, "glob", return_value=[base/"Bad.app"]), \
                 patch.object(Path, "exists", side_effect=PermissionError), patch("subprocess.run") as run:
                run.return_value.returncode = 1
                self.assertIn(str(base/"Bad.app"), scan()["unreadable"])
