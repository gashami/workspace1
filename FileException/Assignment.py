

import csv

def readData():
	myData = list()
	with open('Products.csv', 'r') as dataFile:
		listData = csv.reader(dataFile)
		for row in listData:
			myData.append(row)
	return myData		
			

def main():
	print(readData())
	

if __name__ == '__main__':
	main()
