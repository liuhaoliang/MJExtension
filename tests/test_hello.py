import os
import subprocess
import sys
import unittest

HELLO_PATH = os.path.join(os.path.dirname(__file__), os.pardir, "hello.py")


class TestHello(unittest.TestCase):
    def test_outputs_hello_world(self):
        result = subprocess.run(
            [sys.executable, HELLO_PATH],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Hello World\n")


if __name__ == "__main__":
    unittest.main()
