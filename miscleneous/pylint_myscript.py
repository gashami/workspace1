
#!/usr/bin/env python
import string

shift = 3
choice = raw_input("would you like to encode or decode?")
word = (raw_input("Please enter text"))
letters = string.ascii_letters + string.punctuation + string.digits
encoded = ''
if choice == "encode":
     for letter in word:
        if letter == ' ':
             encoded = encoded + ' '
        else:
            x = letters.index(letter) + shift
            encoded=encoded + letters[x]
if choice == "decode":
     for letter in word:
         if letter == ' ':
             encoded = encoded + ' '
          else:
              x = letters.index(letter) - shift
              encoded = encoded + letters[x]

print encoded







#pylint: disable=trailing-whitespace
''' Adding two integer value'''
def add(a:int, b:int) -> int:
    ''' Adding two integer value'''
    return print(a+b)
    
    
def main():
    ''' main function to call all other methods'''
    add(5,6)


if __name__== "__main__":
    main()
