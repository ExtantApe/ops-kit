"""scripts/readme-check.sh refuses a release when the README lacks the basics (K1056, D454)."""
import os, subprocess, tempfile, unittest

CHECK = os.path.join(os.path.dirname(__file__), "..", "scripts", "readme-check.sh")
GOOD = """# Thing

Makes boats hop over one-block gaps.

**Status:** early, tested with bots only.

## Install or build

Drop the jar in plugins.

## Commands

None.

## License

MIT.
"""


def run(text):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "README.md")
        open(p, "w").write(text)
        r = subprocess.run(["bash", CHECK, p], capture_output=True, text=True)
        return r.returncode, r.stdout


class ReadmeCheck(unittest.TestCase):
    def test_passes(self):
        self.assertEqual(run(GOOD)[0], 0)

    def test_each_missing_piece_is_refused_and_named(self):
        cases = {"Status": GOOD.replace("**Status:**", "Notes:"), "Install": GOOD.replace("## Install or build", "## Setup"),
                 "Commands": GOOD.replace("## Commands", "## Usage"), "License": GOOD.replace("## License", "## Legal"),
                 "title": GOOD.replace("# Thing", "Thing", 1), "placeholders": GOOD.replace("Thing", "{{NAME}}", 1)}
        for word, text in cases.items():
            rc, out = run(text)
            self.assertNotEqual(rc, 0, word)
            self.assertIn(word, out)


if __name__ == "__main__":
    unittest.main()
