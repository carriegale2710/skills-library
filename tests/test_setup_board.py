"""Isolated tests for setup-board.sh.

Run from the repository root with:
    python3 -m unittest discover -s tests -p test_setup_board.py
"""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "plugins/dev-core/skills/repo-board-setup/scripts/setup-board.sh"
)
REPO = "acme/widgets"
BOARD_URL = "https://github.com/orgs/acme/projects/42"

# Model stdout after gh has applied its --jq filter. Log argv before responding
# so each test can check which operations the script attempted.
GH_STUB = """\
import json
import os
import sys

args = sys.argv[1:]
with open(os.environ["GH_CALLS"], "a", encoding="utf-8") as log:
    print(json.dumps(args), file=log)
if len(args) < 2 or args[0] != "project":
    sys.exit("unexpected gh command: " + repr(args))
operation = args[1]
if operation == os.environ.get("GH_FAIL"):
    sys.exit("simulated gh failure")
sys.stdout.write(json.loads(os.environ["GH_OUTPUTS"])[operation])
"""


class SetupBoardTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.sandbox = Path(temp.name)
        gh = self.sandbox / "gh"
        gh.write_text(f"#!{sys.executable}\n{GH_STUB}", encoding="utf-8")
        gh.chmod(0o700)
        self.call_log = self.sandbox / "calls.jsonl"

    def run_setup(self, *args, projects="", fields="Status\nPriority\nSize\n",
                  fail="", template=None):
        self.call_log.unlink(missing_ok=True)
        env = {
            "PATH": os.pathsep.join((str(self.sandbox), os.defpath)),
            "LC_ALL": "C",
            "GH_CALLS": str(self.call_log),
            "GH_FAIL": fail,
            "GH_OUTPUTS": json.dumps({
                "list": projects,
                "copy": "42\n",
                "view": BOARD_URL + "\n",
                "link": "",
                "field-list": fields,
            }),
        }
        if template is not None:
            env.update(TEMPLATE_OWNER=template[0], TEMPLATE_NUMBER=template[1])
        result = subprocess.run(
            [str(SCRIPT), *args], cwd=self.sandbox, env=env,
            stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=5,
        )
        self.calls = (
            [json.loads(line) for line in self.call_log.read_text().splitlines()]
            if self.call_log.exists() else []
        )
        return result

    def assert_operations(self, *operations):
        self.assertEqual([call[:2] for call in self.calls],
                         [["project", operation] for operation in operations])

    def test_new_board_copies_default_template_and_links_destination(self):
        result = self.run_setup(REPO)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertEqual(self.calls, [
            ["project", "list", "--owner", "acme", "--closed", "--limit", "10000",
             "--format", "json", "--jq", '.projects[] | "\\(.number)\\t\\(.title)\\t\\(.closed)"'],
            ["project", "copy", "21", "--source-owner", "carriegale2710",
             "--target-owner", "acme", "--title", "widgets",
             "--format", "json", "--jq", ".number"],
            ["project", "view", "42", "--owner", "acme",
             "--format", "json", "--jq", ".url"],
            ["project", "link", "42", "--owner", "acme", "--repo", "widgets"],
            ["project", "field-list", "42", "--owner", "acme", "--limit", "100",
             "--format", "json", "--jq", ".fields[].name"],
        ])
        self.assertIn('Copied template #21 to "widgets" (#42).', result.stdout)
        self.assertIn(f"Linked #42 to {REPO}.", result.stdout)
        self.assertIn(f"Board: {BOARD_URL}", result.stdout)
        self.assertIn(f"open {BOARD_URL}/workflows", result.stdout)
        self.assertIn(f"Auto-add to project for {REPO}", result.stdout)

    def test_custom_title_and_template_overrides_reach_copy(self):
        result = self.run_setup(REPO, "Widgets * roadmap", template=("templates", "7"))

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assert_operations("list", "copy", "view", "link", "field-list")
        self.assertEqual(self.calls[1][2:9], [
            "7", "--source-owner", "templates", "--target-owner", "acme",
            "--title", "Widgets * roadmap",
        ])

    def test_reuses_exact_numeric_title_instead_of_equivalent_number(self):
        result = self.run_setup(
            REPO, "001", projects="11\t1\tfalse\n42\t001\tfalse\n",
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertIn('Board "001" already exists (#42). Skipping copy.', result.stdout)
        self.assert_operations("list", "view", "link", "field-list")
        self.assertTrue(all(call[2] == "42" for call in self.calls[1:]), self.calls)

    def test_closed_board_is_reused_with_reopen_warning(self):
        result = self.run_setup(REPO, projects="42\twidgets\ttrue\n")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assert_operations("list", "view", "link", "field-list")
        self.assertIn("already exists (#42)", result.stdout)
        self.assertIn("board #42 is closed. Reopen it", result.stderr)

    def test_missing_fields_warn_without_failing_or_matching_similar_names(self):
        result = self.run_setup(
            REPO, fields="Status\nPriority score\nsize\n", template=("templates", "7"),
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr.splitlines(), [
            'Warning: field "Priority" missing. Check template #7.',
            'Warning: field "Size" missing. Check template #7.',
        ])
        self.assertIn(f"Board: {BOARD_URL}", result.stdout)
        self.assertIn("Auto-add", result.stdout)

    def test_invalid_repository_stops_before_calling_gh(self):
        for args, message in [
            ((), "usage: setup-board.sh"),
            (("",), "usage: setup-board.sh"),
            (("widgets",), "repo must be owner/repo"),
            (("/widgets",), "repo must be owner/repo"),
            (("acme/",), "repo must be owner/repo"),
            (("acme/widgets/extra",), "repo must be owner/repo"),
        ]:
            with self.subTest(args=args):
                result = self.run_setup(*args)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(message, result.stderr)
                self.assert_operations()

    def test_gh_failures_stop_at_the_failed_operation(self):
        operations = ("list", "copy", "view", "link", "field-list")
        for index, operation in enumerate(operations):
            with self.subTest(operation=operation):
                result = self.run_setup(REPO, fail=operation)

                self.assertEqual(result.returncode, 1)
                self.assert_operations(*operations[:index + 1])
                self.assertIn("simulated gh failure", result.stderr)
                self.assertNotIn("Manual step", result.stdout)
                if operation == "link":
                    self.assertIn(f"Link to {REPO} failed. Board: {BOARD_URL}", result.stderr)
                    self.assertNotIn("Linked", result.stdout)
                else:
                    self.assertIn("gh auth refresh -s project", result.stderr)
