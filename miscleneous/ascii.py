import sys, os
import string

from collections import Counter

result =  string.ascii_letters + string.digits + string.punctuation

small = string.ascii_lowercase
cap = string.ascii_uppercase
digit = string.digits
letter = string.ascii_letters
hexdigit = string.hexdigits
octdigit = string.octdigits
punctuation = string.punctuation
space = string.whitespace


print(small)
print(cap)
print(digit)
print(letter)
print(hexdigit)
print(octdigit)
print(punctuation)
print(space)

words = ['Amy', 'Anna', 'Robel', 'Amy', 'Amy', 'Anna']

word_Dict = Counter(words)
print(word_Dict)
print(word_Dict.most_common(6))
print(result)
#print(dir(string))

for x in sys.path:
    print(x)
print(__file__)

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

print(project_root)
'''
for i in range(32, 126):
    print(i, chr(i))
   
for x in result:
    print(ord(str(x)))
    
'''


import re

class RegExpression:
     '''
     	compile - It is used to turn a regular pattern into an object of a regular expression that may be used in a number of ways for matching patterns in a string.
	search - It is used to find the first occurrence of a regex pattern in a given string.
	match - It starts matching the pattern at the beginning of the string.
	fullmatch - It is used to match the whole string with a regex pattern.
	split - It is used to split the pattern based on the regex pattern.
	findall - It is used to find all non-overlapping patterns in a string. It returns a list of matched patterns.
	finditer - It returns an iterator that yields match objects.	
	sub - It returns a string after substituting the first occurrence of the pattern by the replacement.
	subn - It works the same as 'sub'. It returns a tuple (new_string, num_of_substitution).
	escape - It is used to escape special characters in a pattern.
	purge - It is used to clear the regex expression cache.
     '''
     def __init__(self, text, pattern):
          self.text = text
          self.pattern = pattern
          
     def regex_search(self):
         match = re.search(r'age: (\d+)', self.text)
         if match:
              print(match.group(0))
              print(match.group(1))
              print(match.group())
              print(len(match.group()))


def main():
    line = 'There is a phone number 12345 in this row and an age: 23'
    pattern = 'age'
    
    regexpression = RegExpression(line, pattern)
    regexpression.regex_search()
    
    
    
if __name__ == '__main__':
     main() 
    
