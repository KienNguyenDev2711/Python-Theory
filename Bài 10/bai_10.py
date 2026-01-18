import math


# Hàm nhập danh sách các số nguyên
def nhap_danh_sach():
    n = int(input("Nhập số lượng phần tử: "))
    a = []
    for i in range(n):
        phan_tu = int(input(f"Nhập phần tử thứ {i+1}: "))
        a.append(phan_tu)
    return a


# Hàm in danh sách các số nguyên
def in_danh_sach(a):
    print("\nDanh sách các phần tử:")
    print(a)


# Hàm tìm phần tử lớn nhất trong mảng
def tim_max(a):
    if len(a) == 0:
        print("Danh sách rỗng!")
        return None
    max_val = max(a)
    print(f"\nPhần tử lớn nhất: {max_val}")
    return max_val


# Hàm tính trung bình cộng các phần tử lẻ trong mảng
def trung_binh_le(a):
    cac_so_le = [x for x in a if x % 2 != 0]
    if len(cac_so_le) == 0:
        print("\nKhông có phần tử lẻ trong danh sách!")
        return None
    tb = sum(cac_so_le) / len(cac_so_le)
    print(f"\nTrung bình cộng các phần tử lẻ: {tb:.2f}")
    return tb


# Hàm sắp xếp mảng theo thứ tự giảm dần
def sap_xep_giam_dan(a):
    a_sorted = sorted(a, reverse=True)
    print("\nDanh sách sau khi sắp xếp giảm dần:")
    print(a_sorted)
    return a_sorted


# Hàm kiểm tra số chính phương
def la_so_chinh_phuong(n):
    if n < 0:
        return False
    sqrt_n = int(math.sqrt(n))
    return sqrt_n * sqrt_n == n


# Hàm tính tổng các phần tử là số chính phương trong mảng
def tong_so_chinh_phuong(a):
    cac_scp = [x for x in a if la_so_chinh_phuong(x)]
    tong = sum(cac_scp)
    print(f"\nCác số chính phương trong danh sách: {cac_scp}")
    print(f"Tổng các số chính phương: {tong}")
    return tong


# Hàm hiển thị menu chức năng
def hien_thi_menu():
    """Hiển thị menu chức năng"""
    print("\n" + "=" * 50)
    print("MENU CHƯƠNG TRÌNH")
    print("=" * 50)
    print("1. In danh sách")
    print("2. Tìm phần tử lớn nhất")
    print("3. Tính trung bình cộng các phần tử lẻ")
    print("4. Sắp xếp giảm dần")
    print("5. Tính tổng số chính phương")
    print("6. Nhập lại danh sách mới")
    print("0. Thoát")
    print("=" * 50)


# Hàm chính
def main():
    """Hàm chính của chương trình"""
    print("CHƯƠNG TRÌNH XỬ LÝ DANH SÁCH")
    print("=" * 50)

    # Nhập danh sách ban đầu
    a = nhap_danh_sach()

    while True:
        hien_thi_menu()
        lua_chon = input("\nNhập lựa chọn của bạn: ")

        if lua_chon == "1":
            in_danh_sach(a)
        elif lua_chon == "2":
            tim_max(a)
        elif lua_chon == "3":
            trung_binh_le(a)
        elif lua_chon == "4":
            sap_xep_giam_dan(a)
        elif lua_chon == "5":
            tong_so_chinh_phuong(a)
        elif lua_chon == "6":
            a = nhap_danh_sach()
        elif lua_chon == "0":
            print("\nCảm ơn bạn đã sử dụng chương trình!")
            break
        else:
            print("\nLựa chọn không hợp lệ! Vui lòng chọn lại.")

        input("\nNhấn Enter để tiếp tục...")


if __name__ == "__main__":
    main()
