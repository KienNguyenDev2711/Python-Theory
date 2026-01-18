import random
from collections import Counter

# Tạo ngẫu nhiên danh sách N phần tử
N = int(input("Nhập số phần tử N: "))
danh_sach = [random.randint(1, 100) for _ in range(N)]

# In danh sách lên màn hình
print("\nDanh sách ban đầu:")
print(danh_sach)

# Đếm số phần tử xuất hiện nhiều nhất trong danh sách
counter = Counter(danh_sach)
max_count = max(counter.values())
phan_tu_nhieu_nhat = [
    phan_tu for phan_tu, count in counter.items() if count == max_count
]

print(f"\nSố lần xuất hiện nhiều nhất: {max_count}")
print(f"Các phần tử xuất hiện nhiều nhất: {phan_tu_nhieu_nhat}")

# Nhập K và X, thêm X vào vị trí K
K = int(input("\nNhập vị trí K (bắt đầu từ 0): "))
X = int(input("Nhập giá trị X cần thêm: "))
danh_sach.insert(K, X)

print(f"\nDanh sách sau khi thêm {X} vào vị trí {K}:")
print(danh_sach)

# Sắp xếp danh sách theo chiều giảm dần
danh_sach.sort(reverse=True)

print("\nDanh sách sau khi sắp xếp giảm dần:")
print(danh_sach)
