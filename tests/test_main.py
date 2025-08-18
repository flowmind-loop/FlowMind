import unittest
from src.main import main

class TestMain(unittest.TestCase):
    def test_main_runs(self):
        # Just check that main() runs without errors
        try:
            main()
            ran = True
        except Exception:
            ran = False
        self.assertTrue(ran)

if __name__ == "__main__":
    unittest.main()