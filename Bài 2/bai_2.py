# Hàm kiểm tra một số có phải là số nguyên tố không
def kiem_tra_nguyen_to(so):
    # Số nguyên tố phải lớn hơn 1
    if so < 2:
        return False

    # Số 2 là số nguyên tố
    if so == 2:
        return True

    # Các số chẵn lớn hơn 2 không phải số nguyên tố
    if so % 2 == 0:
        return False

    # Kiểm tra các ước số lẻ từ 3 đến căn bậc hai của số
    i = 3
    while i * i <= so:
        if so % i == 0:
            return False
        i += 2

    return True


# Hàm liệt kê các số nguyên tố nhỏ hơn n
def liet_ke_so_nguyen_to(n):
    danh_sach_nguyen_to = []

    for so in range(2, n):
        if kiem_tra_nguyen_to(so):
            danh_sach_nguyen_to.append(so)

    return danh_sach_nguyen_to


# Hàm chính
def main():
    print("CHƯƠNG TRÌNH KIỂM TRA VÀ LIỆT KÊ SỐ NGUYÊN TỐ")

    # Kiểm tra một số có phải số nguyên tố không
    print("\n1. Kiểm tra số nguyên tố:")
    try:
        so_can_kiem_tra = int(input("Nhập số cần kiểm tra: "))
        if kiem_tra_nguyen_to(so_can_kiem_tra):
            print(f"=> {so_can_kiem_tra} là số nguyên tố")
        else:
            print(f"=> {so_can_kiem_tra} không phải là số nguyên tố")
    except ValueError:
        print("Lỗi: Vui lòng nhập một số nguyên hợp lệ!")

    # Liệt kê các số nguyên tố nhỏ hơn n
    print("\n2. Liệt kê các số nguyên tố nhỏ hơn n:")
    try:
        n = int(input("Nhập số nguyên dương n: "))

        if n <= 0:
            print("Lỗi: n phải là số nguyên dương!")
        else:
            danh_sach = liet_ke_so_nguyen_to(n)

            if len(danh_sach) == 0:
                print(f"=> Không có số nguyên tố nào nhỏ hơn {n}")
            else:
                print(f"=> Các số nguyên tố nhỏ hơn {n}:")
                print(danh_sach)
                print(f"=> Tổng cộng có {len(danh_sach)} số nguyên tố")

    except ValueError:
        print("Lỗi: Vui lòng nhập một số nguyên hợp lệ!")

    print("\n" + "=" * 50)


if __name__ == "__main__":
    main()
