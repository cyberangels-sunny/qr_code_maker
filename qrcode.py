import qrcode


    
url = input("enter a url : ").strip()
save_path = input("enter a path : ").strip()

qr = qrcode.QRCode()
qr.add_data(url)
img = qr.make_image()
img.save(save_path)


print(" qr code genereted sucessfully ")



