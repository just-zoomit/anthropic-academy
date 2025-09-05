import unittest
from main import calculate_pi

class TestPiCalculation(unittest.TestCase):
    
    def test_default_precision(self):
        """Test that the default precision (5) works correctly"""
        pi_value = calculate_pi()
        self.assertEqual(pi_value, 3.14159)
    
    def test_other_precisions(self):
        """Test the function with different precision levels"""
        self.assertEqual(calculate_pi(1), 3.1)
        self.assertEqual(calculate_pi(2), 3.14)
        self.assertEqual(calculate_pi(3), 3.142)
        self.assertEqual(calculate_pi(4), 3.1416)
        self.assertEqual(calculate_pi(6), 3.141593)
    
    def test_against_known_value(self):
        """Test the result against the known value of pi"""
        known_pi = 3.141592653589793  # Python's math.pi value
        calculated_pi = calculate_pi(5)
        
        # Verify the absolute difference is very small
        self.assertLess(abs(known_pi - calculated_pi), 1e-5)

if __name__ == "__main__":
    unittest.main()