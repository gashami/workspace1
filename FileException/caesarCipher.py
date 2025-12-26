
''' 
  ord() and chr()- are build-in function that facilitate conversion between charcters and their corresponding Unicode 



'''
'''

def encrypt(text, key):
	result = " "
	for ch in text:
		print(ch)
		if(ch.isupper()):
			result += chr((ord(ch) + key - 65) % 26 + 65)
		else:
			result += chr((ord(ch) + key -97) % 26 + 97)
	return result
	
def dencrypt(text, key):
	result = " "
	for ch in text:
		print(ch)
		if(ch.isupper()):
			result += chr((ord(ch) - key - 65) % 26 + 65)
		else:
			result += chr((ord(ch) - key - 97) % 26 + 97)
	return result
def decimal_base(dec, base):
	digit = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
	result = ''
	if base < 2 and base > 36:
		print("base is out of range")
		break
	while dec:
		result += digit[dec % base]
		dec //= base
	return result[::-1]

if __name__ == "__main__":
        dec = 29
        base = 20
        result = decimal_base(dec, base)
        print(result)
        
     
	text = "CAESER CIPHER DEMO Demissew ROBEL"
	key = 4
	print(f'Plain Text:  {text}')
	print(f'Shift Pattern: {str(key)}')
	
	encrypt_txt = encrypt(text, key)
	decrypt_txt = dencrypt(encrypt_txt, key)
	
	print(f'Cipher: {encrypt_txt}')
	print(f'deCipher : {decrypt_txt}')
	
'''

def to_base(n, base):
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""
    while n > 0:
        result = digits[n % base] + result
        n //= base
    return result or "0"
def convert(source, new_base):
    old_base = source[0]
    if ord(old_base) >= ord('A'):
        old_base = ord(old_base) - ord('A') + 10
    else: old_base = int(old_base)
    if ord(new_base) >= ord('A'):
        new_base = (ord(new_base) - ord('A') + 10)
    else: new_base = int(new_base)
    number = source[2:]
    power = len(number)
    decimal = 0
    for digit in number:
        power -= 1
        if ord(digit) >= ord('A'):
            decimal += int((ord(digit) - ord('A') + 10) * (old_base ** power))
        else:
            decimal += int(digit) * (old_base ** power)
    return to_base(decimal, new_base)
print(convert('2.101', 'A'))

print(convert('5.101', 'A'))
print(convert('21.101', 'M'))
print(convert('12.101', 'F'))
print(convert('29.101', 'A'))
print(convert('27.101', 'U'))
print(convert('20.101', 'L'))


