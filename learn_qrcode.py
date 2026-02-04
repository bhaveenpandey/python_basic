import qrcode as qr

s = input("ENTER YOUR LINK")

img = qr.make(s)

a=input("Enter file name ")
img.save(a+".png")