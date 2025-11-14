from wifi_qrcode_generator import wifi_qrcode
wq = wifi_qrcode("VKU-Sinhvien", hidden=False,
authentication_type="WPA",password="ptc555" )
qrcodeimage = wq.make_image()
qrcodeimage.save("qrcode.png")