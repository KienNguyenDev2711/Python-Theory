def la_so_nguyen_to(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def tinh_trung_binh_so_le(arr):
    """Tính trung bình cộng các phần tử lẻ trong mảng"""
    so_le = [x for x in arr if x % 2 != 0]
    if len(so_le) == 0:
        return None
    return sum(so_le) / len(so_le)


def tim_so_nguyen_to(arr):
    """Tìm tất cả các số nguyên tố trong mảng"""
    return [x for x in arr if la_so_nguyen_to(x)]


# Chương trình chính
print("=== CHƯƠNG TRÌNH XỬ LÝ DÃY SỐ ===\n")

# 1. Nhập số tự nhiên N
while True:
    try:
        N = int(input("Nhập số tự nhiên N (N>0): "))
        if N > 0:
            break
        else:
            print("Vui lòng nhập số lớn hơn 0!")
    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ!")

# 2. Nhập N số nguyên tạo thành dãy A
print(f"\nNhập {N} số nguyên:")
A = []
for i in range(N):
    while True:
        try:
            so = int(input(f"Nhập số thứ {i+1}: "))
            A.append(so)
            break
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ!")

print(f"\nDãy A ban đầu: {A}")

# 3. Tính trung bình cộng các phần tử lẻ
trung_binh = tinh_trung_binh_so_le(A)
if trung_binh is not None:
    print(f"\nTrung bình cộng các phần tử lẻ: {trung_binh:.2f}")
else:
    print("\nKhông có phần tử lẻ nào trong dãy!")

# Xóa phần tử tại vị trí M
while True:
    try:
        M = int(input(f"\nNhập vị trí M cần xóa (1 đến {len(A)}): "))
        if 1 <= M <= len(A):
            phan_tu_xoa = A.pop(M - 1)  # M-1 vì chỉ số bắt đầu từ 0
            print(f"Đã xóa phần tử {phan_tu_xoa} tại vị trí {M}")
            print(f"Dãy A sau khi xóa: {A}")
            break
        else:
            print(f"Vui lòng nhập vị trí từ 1 đến {len(A)}!")
    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ!")

# 5. Tạo dãy B chứa các số nguyên tố từ dãy A
B = tim_so_nguyen_to(A)
print(f"\nDãy B (các số nguyên tố trong dãy A): {B}")

if len(B) == 0:
    print("Không có số nguyên tố nào trong dãy A!")
else:
    print(f"Có {len(B)} số nguyên tố trong dãy A")

print("\n=== KẾT THÚC CHƯƠNG TRÌNH ===")
