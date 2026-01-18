# Hàm phân tích số thành thừa số nguyên tố
def phan_tich_thua_so_nguyen_to(n):
    if n <= 1:
        return {}

    thua_so = {}

    # Kiểm tra chia hết cho 2
    while n % 2 == 0:
        thua_so[2] = thua_so.get(2, 0) + 1
        n = n // 2

    # Kiểm tra các số lẻ từ 3 trở đi
    i = 3
    while i * i <= n:
        while n % i == 0:
            thua_so[i] = thua_so.get(i, 0) + 1
            n = n // i
        i += 2

    # Nếu n > 2 thì n là số nguyên tố
    if n > 2:
        thua_so[n] = thua_so.get(n, 0) + 1

    return thua_so


# Hiển thị kết quả phân tích thừa số nguyên tố
def hien_thi_phan_tich(n, thua_so):
    if not thua_so:
        print(f"{n} không thể phân tích được (số <= 1)")
        return

    # Tạo chuỗi biểu diễn dạng a^b * c^d * ...
    cac_thua_so = []
    for so, mu in sorted(thua_so.items()):
        if mu == 1:
            cac_thua_so.append(str(so))
        else:
            cac_thua_so.append(f"{so}^{mu}")

    print(f"{n} = {' × '.join(cac_thua_so)}")


# Chương trình chính
if __name__ == "__main__":
    print("CHƯƠNG TRÌNH PHÂN TÍCH SỐ THÀNH TÍCH CÁC THỪA SỐ NGUYÊN TỐ")
    print("=" * 60)

    try:
        # Nhập số nguyên dương từ người dùng
        n = int(input("\nNhập vào một số nguyên dương n: "))

        if n <= 0:
            print("Lỗi: Vui lòng nhập số nguyên dương (n > 0)")
        else:
            # Phân tích số thành thừa số nguyên tố
            ket_qua = phan_tich_thua_so_nguyen_to(n)

            # Hiển thị kết quả
            print("\nKết quả phân tích:")
            hien_thi_phan_tich(n, ket_qua)

            # Hiển thị chi tiết
            if ket_qua:
                print("\nChi tiết các thừa số nguyên tố:")
                for so, mu in sorted(ket_qua.items()):
                    print(f"  - Số {so} xuất hiện {mu} lần")

    except ValueError:
        print("Lỗi: Vui lòng nhập một số nguyên hợp lệ!")
