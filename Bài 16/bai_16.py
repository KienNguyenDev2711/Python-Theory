# Chương trình tính số vi khuẩn sau H giờ với quy tắc tăng trưởng đặc biệt
import math


# Hàm tính số vi khuẩn sau H giờ
def tinh_so_vi_khuan(N, H):
    so_vi_khuan = N

    for gio in range(1, H + 1):
        if gio % 2 == 0:  # Giờ chẵn
            so_vi_khuan = so_vi_khuan * 2
        else:  # Giờ lẻ
            so_vi_khuan = math.floor(so_vi_khuan * 1.3)

    return so_vi_khuan


# Nhập dữ liệu
print("=== CHƯƠNG TRÌNH TÍNH SỐ VI KHUẨN ===")
N = int(input("Nhập số vi khuẩn ban đầu (N): "))
H = int(input("Nhập số giờ đồng hồ (H): "))

# Tính và in kết quả
ket_qua = tinh_so_vi_khuan(N, H)
print(f"\nSố vi khuẩn tối đa sau {H} giờ là: {ket_qua}")

# Hiển thị quá trình tăng trưởng
print("\n--- Quá trình tăng trưởng ---")
so_vi_khuan = N
print(f"Giờ 0: {so_vi_khuan} vi khuẩn")

for gio in range(1, H + 1):
    if gio % 2 == 0:  # Giờ chẵn
        so_vi_khuan = so_vi_khuan * 2
        print(f"Giờ {gio} (chẵn): {so_vi_khuan} vi khuẩn (x2)")
    else:  # Giờ lẻ
        so_vi_khuan = math.floor(so_vi_khuan * 1.3)
        print(f"Giờ {gio} (lẻ): {so_vi_khuan} vi khuẩn (x1.3)")
