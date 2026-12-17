"""Tests for skills/flow-publish-check/scripts/publish_check.py.

Run from the plugin root:  python -m unittest discover -s tests -v
Each test pairs a negative case with a positive one, so a test cannot pass because the scanner
never looked (law L2: an empty result needs a positive control).
"""
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "skills", "flow-publish-check", "scripts", "publish_check.py")

WORDS = """## Clients
rx: \\bacme\\b
sample: Acme
"""


def run(*args):
    p = subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, encoding="utf-8")
    return p.returncode, p.stdout + p.stderr


class PublishCheck(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.payload = os.path.join(self.root, "dist")
        os.makedirs(self.payload)
        self.words = os.path.join(self.root, "words.txt")
        with open(self.words, "w", encoding="utf-8") as f:
            f.write(WORDS)
        self.write("index.html", "<p>Hello world</p>\n")

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel, text, mode="w"):
        path = os.path.join(self.payload, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, mode, **({} if "b" in mode else {"encoding": "utf-8"})) as f:
            f.write(text)
        return path

    def test_clean_payload_passes_and_reports_what_it_scanned(self):
        code, out = run(self.payload, "--list", self.words)
        self.assertEqual(code, 0, out)
        self.assertIn("1 text files scanned", out)

    def test_forbidden_word_is_found_with_file_and_line(self):
        self.write("about.html", "line one\nWe built this for ACME last year.\n")
        code, out = run(self.payload, "--list", self.words)
        self.assertEqual(code, 1, out)
        self.assertIn("about.html:2: [Clients]", out)

    def test_broken_list_stops_before_scanning(self):
        with open(self.words, "w", encoding="utf-8") as f:
            f.write("## Clients\nrx: \\bacme-corp\\b\nsample: Acme\n")  # sample cannot match
        self.write("about.html", "ACME\n")
        code, out = run(self.payload, "--list", self.words)
        self.assertEqual(code, 2, out)
        self.assertIn("sample not matched", out)
        self.assertNotIn("about.html", out)

    def test_section_without_sample_is_broken(self):
        with open(self.words, "w", encoding="utf-8") as f:
            f.write("## Clients\nrx: \\bacme\\b\n")
        code, out = run(self.payload, "--list", self.words)
        self.assertEqual(code, 2, out)
        self.assertIn("no sample", out)

    def test_dead_pattern_without_its_own_sample_is_broken(self):
        with open(self.words, "w", encoding="utf-8") as f:
            f.write("## Clients\nrx: \\bacme\\b\nrx: \\bglobex\\b\nsample: Acme\n")  # globex never tested
        code, out = run(self.payload, "--list", self.words)
        self.assertEqual(code, 2, out)
        self.assertIn("pattern matches no sample", out)
        self.assertIn("globex", out)

    def test_words_file_without_patterns_is_broken(self):
        with open(self.words, "w", encoding="utf-8") as f:
            f.write("# only comments\n## Clients\n")
        code, out = run(self.payload, "--list", self.words)
        self.assertEqual(code, 2, out)
        self.assertIn("no 'rx:' patterns", out)

    def test_key_pattern_is_found_without_a_words_list(self):
        # Two key kinds that only one built-in pattern each can catch (GitHub token, AWS key id).
        self.write("app.js", "const a = 'ghp_" + "a1" * 18 + "';\nconst b = 'AKIA" + "Z" * 16 + "';\n")
        code, out = run(self.payload)
        self.assertEqual(code, 1, out)
        self.assertEqual(out.count("[built-in: key patterns]"), 2, out)

    def test_private_file_and_git_folder_are_found_by_name(self):
        self.write(".env", "NOTHING=here\n")
        os.makedirs(os.path.join(self.payload, ".git"))
        code, out = run(self.payload)
        self.assertEqual(code, 1, out)
        self.assertIn("private file by name", out)
        self.assertIn("private folder (.git)", out)

    def test_words_file_inside_the_payload_is_not_scanned(self):
        inside = self.write("words.txt", WORDS)
        code, out = run(self.payload, "--list", inside)
        self.assertEqual(code, 0, out)

    def test_exclude_glob_skips_a_file_but_not_others(self):
        self.write("notes/draft.md", "acme\n")
        self.write("page.html", "acme\n")
        code, out = run(self.payload, "--list", self.words, "--exclude", "notes/*")
        self.assertEqual(code, 1, out)
        self.assertNotIn("draft.md", out)
        self.assertIn("page.html", out)

    def test_binary_file_is_skipped_and_counted(self):
        self.write("img.png", b"\x89PNG\x00acme", mode="wb")
        code, out = run(self.payload, "--list", self.words)
        self.assertEqual(code, 0, out)
        self.assertIn("1 binary skipped", out)

    def test_command_runs_only_when_clean(self):
        marker = os.path.join(self.root, "deployed.txt")
        cmd = [sys.executable, "-c", f"open({marker!r}, 'w').write('ok')"]
        code, out = run(self.payload, "--list", self.words, "--", *cmd)
        self.assertEqual(code, 0, out)
        self.assertTrue(os.path.exists(marker), "command should run on a clean payload")
        os.remove(marker)
        self.write("about.html", "acme\n")
        code, out = run(self.payload, "--list", self.words, "--", *cmd)
        self.assertEqual(code, 1, out)
        self.assertFalse(os.path.exists(marker), "command must not run when there are findings")


if __name__ == "__main__":
    unittest.main()
