

def listError():
	err = dir(__builtins__)
	for x in err:
		pass
		#print(x)
		
def test():
	n = 0
	res = 100 / n
	print("Result is", res)


def fileExcept():
	try:
		n = 0
		res = 100 / n
	except ZeroDivisionError:
		print("You can not divide by zero!")
	except ValueError:
		print("Enter a valid number!")
	else:	
		print("Result is", res)
	finally:
		print("Execution complete")

def min(arg1, arg2):
	if arg1 is None or arg2 is None:
		raise TpyeError ("argument to min() cannot be None")
		if arg1 < arg2:
			return arg1
		else:
			return arg2
		

def main():
	listError()
	
	fileExcept()
	
	print(min(x, None))
	
	test()

if __name__ == "__main__":
	#print(dir(locals()['__builtins__']))
	main()
