import qrcode
import sys

def create_qr(url, filename="qrcode.png"):
    print(f"Generating QR code for {url}...")
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)
    print(f"QR code saved as {filename}")

if __name__ == "__main__":
    # If a URL is passed as an argument, use it. Otherwise use a placeholder.
    url = sys.argv[1] if len(sys.argv) > 1 else "https://your-website-url.com"
    create_qr(url)
