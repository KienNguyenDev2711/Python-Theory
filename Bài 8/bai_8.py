# Chương trình xử lý chuỗi

# 1. Nhập vào chuỗi S1
S1 = input("Nhập vào chuỗi S1: ")

# 2. Nhập vào chuỗi con S2 và kiểm tra
S2 = input("Nhập vào chuỗi con S2: ")
if S2 in S1:
    print(f"Chuỗi '{S2}' xuất hiện trong '{S1}'")
else:
    print(f"Chuỗi '{S2}' không xuất hiện trong '{S1}'")

# 3. Nhập số nguyên dương N và thêm S2 vào S1 tại vị trí N
N = int(input("Nhập vị trí N để chèn chuỗi S2: "))
S1_modified = S1[:N] + S2 + S1[N:]
print(f"Chuỗi sau khi chèn: {S1_modified}")

# 4. In chuỗi đảo ngược các từ của S1
# Đảo ngược từng từ (mỗi từ được đảo ngược)
words = S1.split()
reversed_each_word = " ".join([word[::-1] for word in words])
print(f"Chuỗi đảo ngược từng từ: {reversed_each_word}")

# 5. Xóa ký tự tại vị trí K
K = int(input("Nhập vị trí K để xóa ký tự: "))
if 0 <= K < len(S1):
    S1_deleted = S1[:K] + S1[K + 1 :]
    print(f"Chuỗi sau khi xóa ký tự tại vị trí {K}: {S1_deleted}")
else:
    print(f"Vị trí {K} không hợp lệ!")
