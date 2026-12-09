import json
import qrcode

# 1. Your data structure
user_data = {
    "name": "Alice Smith",
    "id": 8472,
    "active": True
}

# 2. Convert the dictionary into a compact JSON string
# Note: We omit 'indent' to keep the text short, which makes the QR code easier to scan
json_string = json.dumps(user_data)

# 3. Initialize the QR code with High (H) error correction
# JSON strings can be long, so high error correction helps keep it readable
qr = qrcode.QRCode(
    version=None,  # Automatically detects the best size block grid
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4
)

# 4. Add data and save the image
qr.add_data(json_string)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save("json_qr.png")

print("QR code containing JSON data has been saved!")