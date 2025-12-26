import unittest
from src_code import calculator

class test_calculator(unittest.TestCase):
	def setUp(self):
		self.cal = calculator(8, 2)
	def tearDown(self):
		del self.cal
	def test_add(self):
		self.assertEqual(self.cal.add(), 10, 'The sum is wrong')
		
	def test_sub(self):
		self.assertEqual(self.cal.sub(), 10, 'The sub is wrong')
		
	def test_multiply(self):
		self.assertEqual(self.cal.multiply(), 16, 'The multiply is wrong')

	def test_divide(self):
		self.assertEqual(self.cal.divide(), 4, 'The divide is wrong')
	
def suite():
	suite = unittest.TestCase
	suite.addTest(test_calculator('test_add'))
	suite.addTest(test_calculator('test_sub'))
	suite.addTest(test_calculator('test_multiply'))
	suite.addTest(test_calculator('test_divide'))


if __name__ == '__main__':
	runner = unittest.TextTestRunner()
	runner.run(suite())

