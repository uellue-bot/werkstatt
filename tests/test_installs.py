"""Tests of the install step's reading of enrolment/installs and of a plugin's installed commit
(change 6-enrolment-machine-half, requirement "What a machine gets is Werkstatt's list, pinned").
The installs themselves are tried in a VM: tests/vm/enrolment-machine-half.sh and the change's
trials.md."""
import importlib.machinery
import importlib.util
import json
import os
import shutil
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STEP = os.path.join(REPO, "enrolment", "place.d", "20-installs")


def load():
    loader = importlib.machinery.SourceFileLoader("installs", STEP)
    spec = importlib.util.spec_from_loader("installs", loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


class Installs(unittest.TestCase):

    def setUp(self):
        self.step = load()
        self.tmp = tempfile.mkdtemp(prefix="test-installs-")
        self.addCleanup(shutil.rmtree, self.tmp)

    def test_the_list_of_the_tree(self):
        plan = self.step.read_installs(REPO)
        self.assertEqual(plan["claude"], "stable")
        self.assertEqual(plan["apt"], ["xvfb", "xterm", "xdotool", "imagemagick", "gh"])
        with open(os.path.join(REPO, "enrolment", "kaizen.pin")) as f:
            pin = dict(line.strip().split("=", 1) for line in f if "=" in line and not line.startswith("#"))
        markets = {p[0]: p for p in plan["plugins"]}
        self.assertEqual(markets["uellue"], ("uellue", pin["repository"] + ".git", pin["commit"], "kaizen"))
        # uellue-bot/werkstatt#49: until the plugin's release, the tip of the bot's fork's build, which holds s1 and
        # s2 (and the fixes of uellue-bot/skills#29)
        self.assertEqual(pin["repository"], "https://github.com/uellue-bot/skills")
        self.assertEqual(pin["commit"], "a92824aaa6c74af40128754e6b1b9574ac8a8bff")
        self.assertRegex(markets["mattpocock"][2], "^[0-9a-f]{40}$")
        self.assertEqual(plan["node"], "22")
        self.assertEqual(plan["npm"], "@fission-ai/openspec")

    def write_list(self, text):
        os.makedirs(os.path.join(self.tmp, "enrolment"))
        shutil.copy(os.path.join(REPO, "enrolment", "kaizen.pin"), os.path.join(self.tmp, "enrolment"))
        with open(os.path.join(self.tmp, "enrolment", "installs"), "w") as f:
            f.write(text)

    def test_a_plugin_without_a_full_commit_is_refused(self):
        self.write_list("plugin=m https://github.com/o/r.git abc1234 p\n")
        with self.assertRaises(self.step.Refused):
            self.step.read_installs(self.tmp)

    def test_an_unknown_line_is_refused(self):
        self.write_list("pip=something\n")
        with self.assertRaises(self.step.Refused):
            self.step.read_installs(self.tmp)

    def test_each_install_is_said_as_it_starts_and_ends(self):
        # Issue 46: the installs take minutes; each item shows as it starts, its result as it ends, not all at
        # the step's end
        said = []

        class Stand:
            def __init__(self, user, home):
                pass

            def __getattr__(self, kind):
                def do(*args):
                    said.append(f"(doing {kind})")
                    return f"{kind} done."
                return do
        self.step.Installs = Stand
        self.step.install(self.step.read_installs(REPO), "egg", self.tmp, said.append)
        self.assertEqual(said[:3], ["Installing Debian packages xvfb xterm xdotool imagemagick gh ...",
                                    "(doing apt)", "apt done."])
        self.assertEqual(said[3], "Installing Claude Code, channel stable ...")
        self.assertIn("Installing the plugin kaizen@uellue ...", said)
        self.assertIn("Installing Node.js 22 ...", said)
        self.assertEqual(said[-3:], ["Installing @fission-ai/openspec with npm ...", "(doing npm)", "npm done."])

    def test_the_installed_commit_is_read_from_claudes_record(self):
        folder = os.path.join(self.tmp, ".claude", "plugins")
        os.makedirs(folder)
        with open(os.path.join(folder, "installed_plugins.json"), "w") as f:
            json.dump({"version": 2, "plugins": {"kaizen@uellue": [
                {"scope": "project", "gitCommitSha": "0" * 40},
                {"scope": "user", "gitCommitSha": "a" * 40}]}}, f)
        self.assertEqual(self.step.installed_commit(self.tmp, "kaizen", "uellue"), "a" * 40)
        self.assertIsNone(self.step.installed_commit(self.tmp, "other", "uellue"))


if __name__ == "__main__":
    unittest.main()
