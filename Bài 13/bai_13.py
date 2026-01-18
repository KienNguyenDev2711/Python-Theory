# Chương trình xử lý chuỗi

# Nhập chuỗi S1 từ bàn phím
S1 = input("Nhập vào chuỗi S1: ")

# Nhập chuỗi con S2
S2 = input("Nhập vào chuỗi con S2: ")

# Kiểm tra S2 có xuất hiện trong S1 hay không
if S2 in S1:
    print(f"Chuỗi '{S2}' xuất hiện trong chuỗi '{S1}'")
else:
    print(f"Chuỗi '{S2}' không xuất hiện trong chuỗi '{S1}'")

# Nhập số nguyên dương N
while True:
    try:
        N = int(input("Nhập vào số nguyên dương N (vị trí chèn): "))
        if N >= 0:
            break
        else:
            print("Vui lòng nhập số nguyên dương!")
    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ!")

# Thêm chuỗi S2 vào chuỗi S1 tại vị trí N
S1_moi = S1[:N] + S2 + S1[N:]
print(f"Chuỗi mới sau khi thêm '{S2}' vào vị trí {N}: {S1_moi}")
