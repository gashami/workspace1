import random
import time
import datetime


from array import *

def pyArray():
	NewArr = array('i', [])
	print(NewArr)

	data = array('i', [2, 4, 5, 6, 1, 6, 7, 8])
	print(data)
	print(len(data))

	for i in range(len(data)):
		print(data[i])

	print(data[1:5])
	print(data[-8:-4])

	data1 = array('i', [10, 20, 30, 40, 50, 60, 70, 80])

	data1.append(90)
	print(data1)

	data.extend(data1)

	print(data)

	data.insert(0, 100)
	print(data)
			
def main():
	pyArray()

if __name__ == '__main__':
	main()