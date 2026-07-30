import pathlib
import unittest


class TestReadmeHtml(unittest.TestCase):
    def test_no_invalid_line_break_tags(self):
        readme_path = pathlib.Path(__file__).resolve().parent.parent / "README.md"
        readme = readme_path.read_text(encoding="utf-8")
        self.assertNotIn(
            "</br>", readme, "README should use standard <br> tags, not </br>"
        )


if __name__ == "__main__":
    unittest.main()
