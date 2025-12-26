
import sys
import re
'''

1. match - re.match(pattern, string, flags=0)
2. search - re.search(pattern, string, flags=0)
3. matching vs searching
4. search and replace - re.sub(pattern, repl, string, flags=0) relpace all occurance of the RE pattern in string with repl.sub(substituting)


'''
line = "Cats are smarter than dogs"

matchObj = re.match(f'(.*) are (.*?) .*', line, re.M | re.I)
searchObj = re.search(r'dogs', line, re.M | re.I)

if matchObj:
	print( "matchObj.group() : ", matchObj.group())
	print( "matchObj.group(1) : ", matchObj.group(1))
	print( "matchObj.group(2) : ", matchObj.group(2))
else:
	print( "No match!!")
if searchObj:
	print("search --> searchObj.group() : ", searchObj.group())
else:
	print("No match !!")
