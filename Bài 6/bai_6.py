# Hàm tính tổng các chữ số của một số có 4 chữ số
def tinh_tong_chu_so(n):
    tong = 0
    while n > 0:
        tong += n % 10
        n //= 10
    return tong


# Hàm kiểm tra số nguyên tố
def kiem_tra_nguyen_to(n):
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


# Chương trình chính
def main():
    print("=" * 50)
    print("CHƯƠNG TRÌNH TÍNH TỔNG CÁC CHỮ SỐ VÀ KIỂM TRA NGUYÊN TỐ")
    print("=" * 50)

    # Nhập số có 4 chữ số
    while True:
        try:
            so = int(input("\nNhập vào một số có 4 chữ số: "))
            if 1000 <= so <= 9999:
                break
            else:
                print("Lỗi: Vui lòng nhập số có 4 chữ số (từ 1000 đến 9999)!")
        except ValueError:
            print("Lỗi: Vui lòng nhập một số nguyên hợp lệ!")

    # Tính tổng các chữ số
    tong = tinh_tong_chu_so(so)
    print(f"\nSố vừa nhập: {so}")
    print(f"Tổng các chữ số: {tong}")

    # Kiểm tra tổng có phải là số nguyên tố không
    if kiem_tra_nguyen_to(tong):
        print(f"Kết luận: {tong} là số nguyên tố")
    else:
        print(f"Kết luận: {tong} không là số nguyên tố")

    print("\n" + "=" * 50)


if __name__ == "__main__":
    main()
