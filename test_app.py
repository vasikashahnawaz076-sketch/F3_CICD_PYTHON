import unittest
from app import add_three_numbers

class TestAddThreeNumbers(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(add_three_numbers(2,3,5),10)

    def test_negative_numbers(self):
        self.assertEqual(add_three_numbers(-1,-2,-3),-6)

    def test_with_zero(self):
        self.assertEqual(add_three_numbers(10,0,5),15)

if __name__ =="__main__":
    unittest.main()


#RUN :python -m unittest test_app.py

