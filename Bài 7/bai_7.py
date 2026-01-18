import random


# Hàm khởi tạo danh sách ngẫu nhiên
def khoi_tao_danh_sach(n):
    return [random.randint(1, 20) for _ in range(n)]


# Hàm xóa phần tử có giá trị K
def xoa_phan_tu(danh_sach, k):
    return [x for x in danh_sach if x != k]


# Hàm kiểm tra đối xứng
def kiem_tra_doi_xung(danh_sach):
    return danh_sach == danh_sach[::-1]


# Hàm sắp xếp danh sách theo chiều tăng dần
def sap_xep_tang_dan(danh_sach):
    return sorted(danh_sach)


# Chương trình chính
if __name__ == "__main__":
    # 1. Nhập N và khởi tạo danh sách
    n = int(input("Nhập số phần tử N: "))
    danh_sach = khoi_tao_danh_sach(n)
    print(f"\nDanh sách ban đầu ({n} phần tử):")
    print(danh_sach)

    # 2. Xóa phần tử có giá trị K
    k = int(input("\nNhập giá trị K cần xóa: "))
    danh_sach_sau_xoa = xoa_phan_tu(danh_sach, k)
    print(f"Danh sách sau khi xóa các phần tử có giá trị {k}:")
    print(danh_sach_sau_xoa)

    # 3. Kiểm tra đối xứng
    if kiem_tra_doi_xung(danh_sach_sau_xoa):
        print("\nDanh sách ĐỐI XỨNG")
    else:
        print("\nDanh sách KHÔNG ĐỐI XỨNG")

    # 4. Sắp xếp tăng dần
    danh_sach_sap_xep = sap_xep_tang_dan(danh_sach_sau_xoa)
    print("\nDanh sách sau khi sắp xếp tăng dần:")
    print(danh_sach_sap_xep)
