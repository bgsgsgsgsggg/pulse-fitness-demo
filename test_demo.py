import unittest

class TestDemo(unittest.TestCase):
    def test_sum(self):
        self.assertEqual(1 + 1, 2)

    def test_string(self):
        self.assertTrue("hello".startswith("he"))

if __name__ == "__main__":
    unittest.main()