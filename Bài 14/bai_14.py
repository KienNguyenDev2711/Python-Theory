# Chương trình xử lý chuỗi

# Nhập chuỗi từ bàn phím
chuoi = input("Nhập vào một chuỗi: ")

# In các từ trong chuỗi, mỗi từ trên một dòng
print("\nCác từ trong chuỗi:")
cac_tu = chuoi.split()
for tu in cac_tu:
    print(tu)

# Đếm số ký tự là chữ cái, chữ số và dấu cách
so_chu_cai = 0
so_chu_so = 0
so_dau_cach = 0

for ky_tu in chuoi:
    if ky_tu.isalpha():
        so_chu_cai += 1
    elif ky_tu.isdigit():
        so_chu_so += 1
    elif ky_tu == " ":
        so_dau_cach += 1

# In kết quả
print(f"\nThống kê:")
print(f"Số ký tự là chữ cái: {so_chu_cai}")
print(f"Số ký tự là chữ số: {so_chu_so}")
print(f"Số dấu cách: {so_dau_cach}")
