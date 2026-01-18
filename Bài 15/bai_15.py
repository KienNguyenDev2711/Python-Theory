# Chương trình tìm số nhỏ nhất trong A nhưng không có trong B

# Nhập dãy số A
A = list(map(int, input("Nhập dãy số A (các số cách nhau bởi khoảng trắng): ").split()))

# Nhập dãy số B
B = list(map(int, input("Nhập dãy số B (các số cách nhau bởi khoảng trắng): ").split()))

# Tìm các số trong A nhưng không có trong B
so_khong_co_trong_B = []
for so in A:
    if so not in B:
        so_khong_co_trong_B.append(so)

# Kiểm tra xem có số nào thỏa mãn không
if len(so_khong_co_trong_B) == 0:
    print("Không có")
else:
    # Tìm số nhỏ nhất
    so_nho_nhat = min(so_khong_co_trong_B)

    # Tìm vị trí xuất hiện cuối cùng của số nhỏ nhất trong A
    vi_tri_cuoi = 0
    for i in range(len(A)):
        if A[i] == so_nho_nhat:
            vi_tri_cuoi = i

    print(f"Số nhỏ nhất trong A nhưng không có trong B: {so_nho_nhat}")
    print(f"Vị trí xuất hiện cuối cùng trong A: {vi_tri_cuoi}")
