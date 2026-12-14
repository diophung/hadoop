"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def maven(path, key):
    # The legacy compiler section uses a nonstandard Xlint element name.
    text = (ROOT / path).read_text(encoding="utf-8")
    props = text.split("<properties>", 1)[1].split("</properties>", 1)[0]
    return re.findall(rf"<{re.escape(key)}>([^<]+)</{re.escape(key)}>", props)


class DependencySecurity(unittest.TestCase):
    def test_jackson2_databind_version(self):
        values = maven("hadoop-project/pom.xml", "jackson2.databind.version")
        self.assertTrue(values, "Missing  jackson2.databind.version")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.9.10.8"))


if __name__ == "__main__":
    unittest.main()
