# qr_code_maker
this python code can make qr code using your depending input  

explaination of a code 

import qrcode   # installed from powershell and import it 


    
url = input("enter a url : ").strip() giving data /link / url /etc .. taking input and remove white line 

save_path = input("enter a path : ").strip()

// this input  save a path of lication save image.png format .. qr code 

qr = qrcode.QRCode()  // use the qr code 
qr.add_data(url)   // pass the value in add func 
img = qr.make_image() // makes a image of a qr  
img.save(save_path)   // andd finally save 

   
print(" qr code genereted sucessfully ")  // last message 

// run 
// python file_name.py





