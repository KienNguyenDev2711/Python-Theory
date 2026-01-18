# Chương trình quản lý danh sách học sinh

# 1. Nhập vào danh sách họ tên của N học sinh
n = int(input("Nhập số lượng học sinh: "))
danh_sach_hoc_sinh = []

print("\nNhập họ tên của các học sinh:")
for i in range(n):
    ho_ten = input(f"Học sinh {i+1}: ")
    danh_sach_hoc_sinh.append(ho_ten)

# 2. In danh sách vừa nhập lên màn hình
print("\n" + "=" * 50)
print("DANH SÁCH HỌC SINH VỪA NHẬP:")
print("=" * 50)
for i, ho_ten in enumerate(danh_sach_hoc_sinh, 1):
    print(f"{i}. {ho_ten}")

# 3. Nhập vào họ tên bất kỳ và kiểm tra có tồn tại trong danh sách không
print("\n" + "=" * 50)
ho_ten_tim = input("Nhập họ tên cần tìm: ")

if ho_ten_tim in danh_sach_hoc_sinh:
    print(f"\n Tìm thấy '{ho_ten_tim}' trong danh sách!")
    # Tìm tất cả các vị trí xuất hiện
    vi_tri = [i + 1 for i, ht in enumerate(danh_sach_hoc_sinh) if ht == ho_ten_tim]
    if len(vi_tri) == 1:
        print(f"Vị trí: {vi_tri[0]}")
    else:
        print(f"Các vị trí: {', '.join(map(str, vi_tri))}")
else:
    print(f"\n Không tìm thấy '{ho_ten_tim}' trong danh sách!")

# 4. Tách họ đệm và tên, sau đó sắp xếp theo tên
print("\n" + "=" * 50)
print("PHÂN TÍCH HỌ ĐỆM VÀ TÊN:")
print("=" * 50)

danh_sach_phan_tich = []
for ho_ten in danh_sach_hoc_sinh:
    # Tách thành các phần
    cac_phan = ho_ten.strip().split()
    if len(cac_phan) > 0:
        ten = cac_phan[-1]  # Phần cuối cùng là tên
        ho_dem = " ".join(cac_phan[:-1])  # Các phần còn lại là họ đệm
        danh_sach_phan_tich.append(
            {"ho_ten_day_du": ho_ten, "ho_dem": ho_dem, "ten": ten}
        )

# Hiển thị phân tích
for item in danh_sach_phan_tich:
    print(f"Họ đệm: {item['ho_dem']:20} | Tên: {item['ten']}")

# Sắp xếp theo tên (tăng dần)
danh_sach_phan_tich.sort(key=lambda x: x["ten"])

print("\n" + "=" * 50)
print("DANH SÁCH SAU KHI SẮP XẾP THEO TÊN:")
print("=" * 50)
for i, item in enumerate(danh_sach_phan_tich, 1):
    print(f"{i}. {item['ho_ten_day_du']:30} (Tên: {item['ten']})")

print("\n" + "=" * 50)
print("Chương trình kết thúc!")
print("=" * 50)
