# Hàm kiểm tra số hoàn hảo
def kiem_tra_so_hoan_hao(n):
    if n <= 0:
        return False

    tong_uoc = 0
    for i in range(1, n):
        if n % i == 0:
            tong_uoc += i

    return tong_uoc == n


# Hàm hiển thị các số hoàn hảo trong danh sách
def hien_thi_so_hoan_hao(danh_sach):
    so_hoan_hao = []
    for so in danh_sach:
        if kiem_tra_so_hoan_hao(so):
            so_hoan_hao.append(so)

    if so_hoan_hao:
        print(f"Các số hoàn hảo trong danh sách: {so_hoan_hao}")
    else:
        print("Không có số hoàn hảo trong danh sách")


# Hàm xóa phần tử tại vị trí m
def xoa_phan_tu(danh_sach, m):
    if 1 <= m <= len(danh_sach):
        phan_tu_xoa = danh_sach.pop(m - 1)  # m-1 vì index bắt đầu từ 0
        print(f"Đã xóa phần tử {phan_tu_xoa} tại vị trí {m}")
        return True
    else:
        print(f"Vị trí {m} không hợp lệ. Danh sách có {len(danh_sach)} phần tử")
        return False


# Hàm sắp xếp danh sách theo yêu cầu
def sap_xep_duong_am_khong(danh_sach):
    duong = [x for x in danh_sach if x > 0]
    am = [x for x in danh_sach if x < 0]
    khong = [x for x in danh_sach if x == 0]

    return duong + am + khong


def main():
    # Nhập số N
    while True:
        try:
            N = int(input("Nhập số tự nhiên N (N>0): "))
            if N > 0:
                break
            else:
                print("N phải lớn hơn 0. Vui lòng nhập lại!")
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ!")

    # Nhập danh sách N giá trị nguyên
    danh_sach = []
    print(f"\nNhập {N} giá trị nguyên:")
    for i in range(N):
        while True:
            try:
                gia_tri = int(input(f"  Phần tử thứ {i+1}: "))
                danh_sach.append(gia_tri)
                break
            except ValueError:
                print("  Vui lòng nhập một số nguyên hợp lệ!")

    print(f"\nDanh sách ban đầu: {danh_sach}")

    # Hiển thị các số hoàn hảo
    print("\n--- Kiểm tra số hoàn hảo ---")
    hien_thi_so_hoan_hao(danh_sach)

    # Xóa phần tử tại vị trí m
    print(f"\n--- Xóa phần tử ---")
    while True:
        try:
            m = int(input(f"Nhập vị trí m cần xóa (1-{len(danh_sach)}): "))
            if xoa_phan_tu(danh_sach, m):
                break
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ!")

    print(f"Danh sách sau khi xóa: {danh_sach}")

    # Sắp xếp: dương, âm, 0
    print("\n--- Sắp xếp danh sách ---")
    danh_sach_sap_xep = sap_xep_duong_am_khong(danh_sach)
    print(f"Danh sách sau khi sắp xếp (dương -> âm -> 0): {danh_sach_sap_xep}")


if __name__ == "__main__":
    main()
