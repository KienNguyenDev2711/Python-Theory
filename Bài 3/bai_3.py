# Hàm kiểm tra một số có phải là số hoàn hảo không
# Số hoàn hảo là số bằng tổng các ước số thực sự của nó (các ước nhỏ hơn chính nó)
# Ví dụ: 6 = 1 + 2 + 3 (6 là số hoàn hảo)
def kiem_tra_so_hoan_hao(so):
    if so <= 1:
        return False

    # Tính tổng các ước số của so (không bao gồm chính nó)
    tong_uoc = 0
    for i in range(1, so):
        if so % i == 0:
            tong_uoc += i

    # Kiểm tra xem tổng các ước có bằng số ban đầu không
    return tong_uoc == so


# Hàm liệt kê tất cả các số hoàn hảo nhỏ hơn n
def liet_ke_so_hoan_hao(n):
    print(f"\nCác số hoàn hảo nhỏ hơn {n}:")
    dem = 0

    for so in range(1, n):
        if kiem_tra_so_hoan_hao(so):
            # Hiển thị số hoàn hảo và các ước của nó
            uoc_so = [i for i in range(1, so) if so % i == 0]
            print(f"  {so} = {' + '.join(map(str, uoc_so))}")
            dem += 1

    if dem == 0:
        print(f"  Không có số hoàn hảo nào nhỏ hơn {n}")
    else:
        print(f"\nTổng cộng: {dem} số hoàn hảo")


# Chương trình chính
def main():
    print("CHƯƠNG TRÌNH KIỂM TRA VÀ LIỆT KÊ SỐ HOÀN HẢO")

    # Nhập số n từ bàn phím
    while True:
        try:
            n = int(input("\nNhập số nguyên dương n: "))
            if n > 0:
                break
            else:
                print("Vui lòng nhập số nguyên dương (n > 0)!")
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ!")

    # Liệt kê các số hoàn hảo nhỏ hơn n
    liet_ke_so_hoan_hao(n)

    # Kiểm tra một số cụ thể
    print("\n" + "=" * 50)
    print("KIỂM TRA SỐ CỤ THỂ")
    print("=" * 50)

    while True:
        try:
            so_can_kiem_tra = int(input("\nNhập số cần kiểm tra (nhập 0 để thoát): "))
            if so_can_kiem_tra == 0:
                print("\nKết thúc chương trình. Cảm ơn bạn!")
                break

            if kiem_tra_so_hoan_hao(so_can_kiem_tra):
                uoc_so = [
                    i for i in range(1, so_can_kiem_tra) if so_can_kiem_tra % i == 0
                ]
                print(f"{so_can_kiem_tra} là số hoàn hảo!")
                print(f"  {so_can_kiem_tra} = {' + '.join(map(str, uoc_so))}")
            else:
                print(f"{so_can_kiem_tra} không phải là số hoàn hảo")
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ!")


if __name__ == "__main__":
    main()
