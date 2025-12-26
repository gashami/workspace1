
import unittest

import src_code

class FirstTest(unittest.TestCase):
	def setUp(self):
		self.a = 10
		self.b = 20
		name = self.shortDescription()
		if name == "Add":
			self.a = 10
			self.b = 90
			print(name, self.a, self.b)
		if name == "Sub":
			self.a = 50
			self.b = 60
			print(name, self.a, self.b)
	def tearDown(self):
		print('\nend of test', self.shortDescription())
	
	def test_add(self):
		""" Add """
		self.assertTrue(src_code.add(self.a, self.b) == 100)
	def test_sub(self):
		""" Sub """
		self.assertTrue(src_code.sub(self.a, self.b) == -10)
	 
	

if __name__ == '__main__':
	unittest.main()			
