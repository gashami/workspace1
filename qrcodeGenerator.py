#!/usr/bin/env python


from PIL import Image
import qrcode

def qrCodeGen():
        
	#Create a QR code object with large sizw and higher error correction
	qr = qrcode.QRCode(version=3, box_size=20, border=10, error_correction=qrcode.constants.ERROR_CORRECT_H)

        #Define the data to be encoded in the QR code
	data = "http://www.google.com"
	'''
	vcard = """
		BEGIN:VCARD
		VERSION:4.0
		FN: Brook Ashami
		ORG: Example Company
		TITLE: CEO
		TEL; TYPE = WORK: (555) 555-55555
		EMAIL, TYPE=PREF, INTERNET:bashami@example.com
		URL:https://www.example.com
		END:VCARD """"
		
		# Open the logo or image file
		logo = Image.open("logo.png")
		
		# Resize the logo or image if needed
		
		logo = logo.resize((50,50))
		
		# Position the logo or image in the center of the QR code
		img_w, img_h = img.size
		
		logo_w, logo_h = logo_size
		
		pos = ((img_w - logo_w)//2, (img_h - logo_h)//2)
		
		img.paste(logo, pos)
	'''
	#Add the data to the QR code object
	qr.add_data(data)
	
	#m Make the QR code
	qr.make(fit=True)

        # Create an imagef from QR code with a black fill color and white backgraund
	img = qr.make_image(fill_color="black", back_color="White")
        # Save the QR code image
	img.save("qr_code.png")
        
def pythonTest():
    docstring = """
    	As the name suggests, ‘slicing’ is taking parts of.
	Syntax for slicing is [start : stop : step]
	start is the starting index from where to slice a list or tuple
	stop is the ending index or where to sop.
	step is the number of steps to jump.
	Default value for start is 0, stop is number of items, step is 1.
	Slicing can be done on strings, arrays, lists, and tuples.
	numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
	print(numbers[1 : : 2])  #output : [2, 4, 6, 8, 10]

    """
    nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  
    #slice numd[start:stop:step]
    print(nums[1::2])
    print(nums[1:6])
    print(nums[:10:-2])
    
        

def main():
    qrCodeGen()
    pythonTest()
    
if __name__=="__main__":
     main()
