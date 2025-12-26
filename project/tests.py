import unittest
from code.my_calculations import Calculations

class TestCalculations(unittest.TestCase):

     def setUp(self):
         self.calculation = Calculations(8, 2)         
         
     def test_sum(self):         
         self.assertEqual(self.calculation.get_sum(), 10, 'This sum is wrong')
     
     def test_difference(self):         
         self.assertEqual(self.calculation.get_difference(), 6, 'This difference is wrong')
         
     def test_product(self):        
         self.assertEqual(self.calculation.get_product(), 16, 'This product  is wrong')
     
     def test_quotient(self):         
         self.assertEqual(self.calculation.get_quotient(), 4, 'This quotient is wrong')    



if __name__ == '__main__':
     unittest.main()
