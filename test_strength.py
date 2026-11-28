import unittest
from strength import rate, entropy_bits

class T(unittest.TestCase):
    def test_common(self): self.assertEqual(rate("Password"), "very weak")
    def test_empty(self): self.assertEqual(entropy_bits(""), 0.0)
    def test_long_mixed(self): self.assertIn(rate("Tr0ub4dor&3xK!9z"), ("strong", "very strong"))
    def test_short(self): self.assertEqual(rate("ab1"), "very weak")
if __name__ == "__main__": unittest.main()
