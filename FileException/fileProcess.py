import re


fileName = 'inputdata.txt'
fileName1 = 'outputdata.txt'
file_content = []
input_data = 'dna_data.txt'

def read_dna_data(data):
	dna_data = []
	with open(data, 'r') as file:
		for line in file:
			dna_data.append(line)
	return dna_data
	
def read_to_File1(): 
	
	with open(fileName, 'r') as file:
		for line in file:
			file_content.append(line)
			#print(line)

print(file_content)
def read_to_File2(): 
	with open(fileName, 'r') as file:
		hander = file.readline()
		print(hander)

def read_to_File3(): 
	with open(fileName, 'r') as file:
		hander = file.readlines()
		print(hander)
def read_to_File4(): 	
	with open(fileName, 'r') as file:
		hander = file.read(50)
		print(hander)
	
def Write_to_File1(): 	
	with open(fileName1, 'w') as file:
		for line in fileName1:
			file.write(line)

def reExpresion():
	str_list = read_dna_data(input_data)
	pattern = r'AGC'
	print(str(str_list).count('AGC'))
	match = re.search(pattern, str(str_list))
	match1 = re.findall(pattern, str(str_list))
	print(match1)
	if match:
		print('found', match.groups())
	else:
		print('did not find')
def group_extraction():
	str = 'purple alice-b@google.com monkey dishwasher'
	string="Simple is better than complex. Complex is better than complicated."
	pattern = r'([\w.-]+)@([\w._]+)'
	prog = re.compile(r'is')       #r'([\w.-]+)@([\w.-|+))
	obj = prog.match(string)
	obj1 = prog.search(string)
	obj2 = prog.findall(string)
	obj3 = prog.sub(r'was', string)
	print(obj)
	print(obj1)
	print(obj1.start(), obj1.end())
	print(obj2)
	print(obj3)
	match = re.search(pattern, str)
	if match:
		print(match.group())
		print(match.group(1))
		print(match.group(2))


'''
Dunder method (magic) method
1. creating an object ( __init__)
2. comparing two objects ( __eq__)
3. printing an object(__str__)

'''
class Product:
    def __init__(self, name: str, price: int) -> None:
        self.name = name
        self.price = price

    def __eq__(self, other: "Product") -> bool:
        return self.name == other.name and self.price == other.price


class test:
	def __init__(self, data):
		self.data = data
	def __eq__(self, other):
		return self.data == other.data
		
class dunder_class_comparsion:
	def __init__(self, value):
		self.value = value
	def __eq__(self, other):
		return self.value == other.value
	def __gt__(self, other):
		return self.value > other.value
	def __lt__(self, other):
		return self.value < other.value
	def __ge__(self, other):
		return self.value <= other.value
	def __le__(self, other):
		return self.value <= other.value
	def __ne__(self, other):
		return self.value != other.value
class dunder_class_arthmetic:
	def __init__(self, x, y):
		self.x = x
		self.y = y
	def __add__(self, other):
		return self.x + other.x
	
def dunder_method():
     obj1 = dunder_class_comparsion(20)
     obj2 = dunder_class_comparsion(20)
     obj3 = dunder_class_comparsion(40)
     obj4 = dunder_class_comparsion(10)
     print(obj1 == obj2)    
     print(obj1 <= obj2)
     print(obj1 >= obj2)
     print(obj1 > obj2)
     print(obj1 < obj3)
     print(obj1 != obj4)

class dunder_iter:
	def __init__(self, data):
		self.data = data
	def __iter__(self):
		return iter(self.data)
def dunder_iter_method():
	list_data = [1, 2, 3, 4, 5, 6, 7, 8, 9]
	mylist = dunder_iter(list_data)
	for item in mylist:
		print(item, end='')   
		print() 						
def main():
	#read_to_File1()
	#read_to_File2()
	#read_to_File3()
	#read_to_File4()
	reExpresion()
	group_extraction()
	#print(read_dna_data(input_data))
if __name__ == '__main__':
	#main()
	dunder_method()
	product_1 = Product("Laptop", 999)
	product_2 = Product("Laptop", 999)
	product_3 = Product("Smartphone", 699)

	print(product_1 == product_2)  # True
	print(product_1 == product_3)  # False
	
	obj = test(30)
	obj1 = test(30)
	print(obj == obj1)
	
	
	dunder_iter_method()	
