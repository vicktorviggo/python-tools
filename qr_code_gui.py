import os
import sys
import tkinter as tk
from tkinter import messagebox

try:
    import qrcode
    from PIL import Image
except ImportError as exc:
    root = tk.Tk()
    root.withdraw()
    missing = str(exc).split("named ")[-1].strip("'\" ")
    messagebox.showerror(
        "Missing Dependency",
        f"Required Python module is not installed: {missing}\n\n"
        "Install it with:\n"
        "python -m pip install qrcode pillow"
    )
    sys.exit(1)

# qrcode documentation: https://pypi.org/project/qrcode/
Window_resolution = "370x210"
default_file_name = "qrcode.png"

# Get the user's desktop path
DESKTOP = os.path.join(os.path.expanduser("~"), "Desktop")

# Find an available filename (qrcode.png, qrcode1.png, ...)
def get_available_filename(base_name=default_file_name):
    name, ext = os.path.splitext(base_name)
    counter = 0
    while True:
        filename = f"{name}{counter if counter else ''}{ext}"
        full_path = os.path.join(DESKTOP, filename)
        if not os.path.exists(full_path):
            return full_path
        counter += 1

# Dynamically scale QR code size based on data length
def get_qr_size(data):
    # Minimum size 200, increase by 10 per 10 chars, max 800
    length = len(data)
    size = min(800, max(200, 200 + (length // 10) * 10))
    return size

# Main QR code generation logic
def generate_qr():
    QRData = entry.get().strip()
    img_name = name_entry.get().strip()
    if not QRData:
        messagebox.showerror("Input Error", "Please enter a QRData.")
        return
    size = get_qr_size(QRData)
    qr = qrcode.QRCode(
        version=None,  # Let qrcode determine best version
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=2,
        border=4,
    )
    qr.add_data(QRData)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert('RGB')
    if img_name:
        # Ensure .png extension
        if not img_name.lower().endswith('.png'):
            img_name += '.png'
        save_path = os.path.join(DESKTOP, img_name)
        # Avoid overwrite: if file exists, use generator
        if os.path.exists(save_path):
            save_path = get_available_filename(img_name)
    else:
        save_path = get_available_filename()
    img.save(save_path)
    messagebox.showinfo("Success", f"QR code saved to:\n{save_path}")

# GUI setup
root = tk.Tk()
root.title("QR Code Generator")
root.resizable(False, False)
root.geometry(Window_resolution)

frame = tk.Frame(root, padx=20, pady=20)
frame.pack(fill=tk.BOTH, expand=True)


# QRData label and entry
label = tk.Label(frame, text="Enter Data/URL/Link:")
label.pack(anchor="w")
entry = tk.Entry(frame, width=40)
entry.pack(pady=(0, 10))
entry.focus()

# Image name label and entry
name_label = tk.Label(frame, text="Image Name (optional):")
name_label.pack(anchor="w")
name_entry = tk.Entry(frame, width=40)
name_entry.pack(pady=(0, 10))

gen_btn = tk.Button(frame, text="Generate QR Code", command=generate_qr, height=4)
gen_btn.pack(fill=tk.X)

root.mainloop()