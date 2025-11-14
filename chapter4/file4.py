import qrcode
from PIL import Image
url = "https://www.vku.udn.vn" # Generate QR code for a URL
qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L,
box_size=8, border=5)
qr.add_data(url)
qr.make(fit=True)
# Create an image with logo
image = qr.make_image(fill_color="black", back_color="pink")
logo = Image.open("vkulogo.png") # Add logo to the QR code
logo_size = logo.size[0] // 4
# resizing with anti-aliasing
logo = logo.resize((logo_size, logo_size), Image.LANCZOS)
image.paste(logo, ((image.size[0] - logo.size[0]) // 2, (image.size[1] - logo.size[1]) // 2))
image.save("qr_code.png") # Save the image
Image.open("qr_code.png") # Open the image