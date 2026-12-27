import qrcode
import barcode
from barcode.writer import ImageWriter

qr = qrcode.make("Jannatul Mawa")
qr.save("mawa_qr.png")

code = barcode.get(
    "code128",
    "1234567890",
    writer=ImageWriter()
)

code.save("mawa_barcode")

print("QR Code and Barcode Created")