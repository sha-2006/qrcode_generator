import qrcode
data=input('Enter the text or URL to encode in QR code:')
filename=input('Enter the filename to save the QR code image (with .png extension):')
qr=qrcode.QRCode(box_size=7,border=7)
qr.add_data(data)
image=qr.make_image(fill_color='black',back_color='white')
image.save(filename)
print(f'QR code saved as {filename}')