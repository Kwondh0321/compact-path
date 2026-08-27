import unittest
from compact_path import compact

class Tests(unittest.TestCase):
    def test_bound(self):
        value = compact("/a/very/long/path/to/file.txt", 20)
        self.assertLessEqual(len(value), 20)
        self.assertTrue(value.endswith("file.txt"))

if __name__ == "__main__":
    unittest.main()
