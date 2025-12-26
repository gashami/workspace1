
import unittest

def suite():
	suite = unittest.TestCase
	suite.addTest(test_calculator('test_add'))
	suite.addTest(test_calculator('test_sub'))
	suite.addTest(test_calculator('test_multiply'))
	suite.addTest(test_calculator('test_divide'))


if __name__ == '__main__':
	runner = unittest.TextTestRunner()
	runner.run(suite())

