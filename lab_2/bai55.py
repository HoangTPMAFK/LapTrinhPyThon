import zipfile
import os

def compress_file(input_filename, output_zip):
    """Nén một tệp vào file ZIP"""
    with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
        zipf.write(input_filename, os.path.basename(input_filename))
    print(f"Đã nén '{input_filename}' thành '{output_zip}'")

def decompress_file(zip_filename, extract_to='.'):
    """Giải nén toàn bộ nội dung ZIP vào thư mục chỉ định"""
    with zipfile.ZipFile(zip_filename, 'r') as zipf:
        zipf.extractall(path=extract_to)
    print(f"Đã giải nén '{zip_filename}' vào thư mục '{extract_to}'")

# Chương trình chính
print("Chọn chức năng:")
print("1. Nén tệp")
print("2. Giải nén tệp ZIP")
choice = input("Nhập lựa chọn (1 hoặc 2): ").strip()

if choice == "1":
    input_file = input("Nhập tên tệp cần nén (ví dụ: data.txt): ").strip()
    if os.path.exists(input_file):
        output_zip = input("Nhập tên file ZIP đầu ra (ví dụ: archive.zip): ").strip()
        compress_file(input_file, output_zip)
    else:
        print("Tệp không tồn tại!")
elif choice == "2":
    zip_file = input("Nhập tên file ZIP cần giải nén (ví dụ: archive.zip): ").strip()
    if os.path.exists(zip_file):
        folder = input("Nhập thư mục giải nén (Enter