import tempfile
import unittest
from pathlib import Path

from diskuse import folder_sizes


class FolderSizesTests(unittest.TestCase):
    def test_largest_folder_comes_first(self) -> None:
        with tempfile.TemporaryDirectory() as root:
            for name, size in (("small", 1), ("large", 9)):
                folder = Path(root, name)
                folder.mkdir()
                (folder / "data").write_bytes(b"x" * size)
            self.assertEqual(folder_sizes(Path(root)), [("large", 9), ("small", 1)])
