import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import pr_screenshots_check as c  # noqa: E402

IMG = "![dash-390-light, commit abc1234](https://github.com/caboose-ai/dash/blob/abc1234/pr-1/dash-390-light.png?raw=true)"
HEAD = "## What and why\n\nx\n\n## Screenshots\n\n"
TAIL = "\n\n## Deploy impact\n\n- [ ] No deploy needed\n"
TEMPLATE_COMMENT = "<!-- Required for visible change. Otherwise: No visible change: <reason> -->"


class Body(unittest.TestCase):
    def test_with_picture(self):
        self.assertTrue(c.check_body(HEAD + IMG + TAIL)[0])

    def test_with_html_img(self):
        self.assertTrue(c.check_body(HEAD + '<img src="https://x/y.png" width="300">' + TAIL)[0])

    def test_no_visible_change(self):
        self.assertTrue(c.check_body(HEAD + "No visible change: Go handler only." + TAIL)[0])

    def test_no_visible_change_without_reason(self):
        self.assertFalse(c.check_body(HEAD + "No visible change:" + TAIL)[0])

    def test_empty_section(self):
        self.assertFalse(c.check_body(HEAD + TAIL)[0])

    def test_only_template_comment(self):
        self.assertFalse(c.check_body(HEAD + TEMPLATE_COMMENT + TAIL)[0])

    def test_picture_in_comment_does_not_count(self):
        self.assertFalse(c.check_body(HEAD + "<!-- " + IMG + " -->" + TAIL)[0])

    def test_no_section(self):
        self.assertFalse(c.check_body("## What and why\n\nx\n" + TAIL)[0])

    def test_empty_body(self):
        self.assertFalse(c.check_body("")[0])
        self.assertFalse(c.check_body(None)[0])

    def test_picture_in_other_section_does_not_count(self):
        body = "## What and why\n\n" + IMG + "\n\n## Screenshots\n\n" + TAIL
        self.assertFalse(c.check_body(body)[0])

    def test_subheadings_stay_in_section(self):
        body = HEAD + "### Before\n\n### After\n\n" + IMG + TAIL
        self.assertTrue(c.check_body(body)[0])

    def test_section_at_end_of_body(self):
        self.assertTrue(c.check_body("## Screenshots\n" + IMG)[0])


class Files(unittest.TestCase):
    def test_default_hits(self):
        files = ["web/index.html", "a/b/site.css", "x.tmpl", "templates/a.txt",
                 "app/static/logo.svg", "ui/App.tsx", "ui/B.jsx"]
        self.assertEqual(c.visible_files(files, c.DEFAULT_PATTERNS), files)

    def test_dot_directory_paths(self):
        files = [".storybook/x.html", "./.hidden/page.css", "./web/a.html"]
        self.assertEqual(c.visible_files(files, c.DEFAULT_PATTERNS),
                         [".storybook/x.html", ".hidden/page.css", "web/a.html"])
        self.assertEqual(c.visible_files(["./app/static/a.txt"], "static/"), ["app/static/a.txt"])

    def test_default_misses(self):
        files = ["main.go", "README.md", "docs/templates-notes.md", "src/statics.go"]
        self.assertEqual(c.visible_files(files, c.DEFAULT_PATTERNS), [])

    def test_custom_patterns(self):
        self.assertEqual(c.visible_files(["a.lua", "b.go"], "*.lua"), ["a.lua"])


class Main(unittest.TestCase):
    def run_main(self, body, files, tmp):
        b, f = os.path.join(tmp, "b"), os.path.join(tmp, "f")
        with open(b, "w") as fh:
            fh.write(body)
        with open(f, "w") as fh:
            fh.write("\n".join(files))
        return c.main(["--body-file", b, "--files-file", f])

    def test_exit_codes(self):
        import tempfile
        with tempfile.TemporaryDirectory() as t:
            self.assertEqual(self.run_main(HEAD + TAIL, ["main.go"], t), 0)
            self.assertEqual(self.run_main(HEAD + TAIL, ["a.html"], t), 1)
            self.assertEqual(self.run_main(HEAD + IMG + TAIL, ["a.html"], t), 0)
            self.assertEqual(self.run_main(HEAD + "No visible change: x" + TAIL, ["a.html"], t), 0)


if __name__ == "__main__":
    unittest.main()
