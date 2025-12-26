import unittest
from code.my_calculations import Calculations

class TestCalculations(unittest.TestCase):

     @classmethod
     def setUpClass(self):   # def setUp(self):
         self.calculation = Calculations(8, 2)         
         self.cal = Calculations(8, 0) 
     def test_sum(self):         
         self.assertEqual(self.calculation.get_sum(), 10, 'This sum is wrong')
     
     def test_difference(self):         
         self.assertEqual(self.calculation.get_difference(), 6, 'This difference is wrong')
         
     def test_product(self):        
         self.assertEqual(self.calculation.get_product(), 16, 'This product  is wrong')
     
     def test_quotient(self):         
         self.assertEqual(self.calculation.get_quotient(), 4, 'This quotient is wrong')    
         with self.assertRaises(ZeroDivisionError):
             self.cal.get_quotient()


def make_suite():
    
if __name__ == '__main__':
     # unittest.main(verbosity=2)
     #create a test suite with your test cases
     test_suite = unittest.TestLoader().loadTestsFromTestCase(TestCalculations)
     
     #Create a TextTestRunner instance and run the tests with verbosity level 2
     test_runner = unittest.TextTestRunner(verbosity=2)
     test_runner.run(test_suite)
