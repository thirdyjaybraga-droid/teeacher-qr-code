import qrcode
import os

# Example teacher list
teachers = [
    {"id": "T001", "name": "Alice Johnson"},
    {"id": "T002", "name": "Bob Smith"},
    {"id": "T003", "name": "Charlie Brown"},
]

# Folder to save QR codes
os.makedirs("teacher_qr_codes", exist_ok=True)

for teacher in teachers:
    data = f"{teacher['id']}|{teacher['name']}"
    qr = qrcode.make(data)
    qr.save(f"teacher_qr_codes/{teacher['id']}.png")

print("✅ QR Codes generated in 'teacher_qr_codes/' folder")
