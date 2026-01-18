# Bài 1: Tính số Fibonacci

# Hàm tính số Fibonacci bằng phương pháp đệ quy
def fibonacci_recursive(n):
    if n == 1:
        return 1
    elif n == 2:
        return 1
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


# Tính số Fibonacci bằng phương pháp không đệ quy (sử dụng vòng lặp)
def fibonacci_iterative(n):
    if n == 1 or n == 2:
        return 1

    # Khởi tạo hai số Fibonacci đầu tiên
    f1 = 1  # F(1)
    f2 = 1  # F(2)

    # Tính từ F(3) đến F(n)
    for i in range(3, n + 1):
        f_current = f1 + f2
        f1 = f2
        f2 = f_current

    return f2


# Hàm main để test và so sánh hai phương pháp
def main():
    print("CHƯƠNG TRÌNH TÍNH SỐ FIBONACCI")

    # Nhập số n từ người dùng
    try:
        n = int(input("\nNhập số n (n >= 1): "))

        if n < 1:
            print("Lỗi: n phải >= 1")
            return

        # Tính bằng phương pháp đệ quy
        print(f"\n--- Phương pháp ĐỆ QUY ---")
        result_recursive = fibonacci_recursive(n)
        print(f"F({n}) = {result_recursive}")

        # Tính bằng phương pháp không đệ quy
        print(f"\n--- Phương pháp KHÔNG ĐỆ QUY (Lặp) ---")
        result_iterative = fibonacci_iterative(n)
        print(f"F({n}) = {result_iterative}")

        # Hiển thị dãy Fibonacci từ F(1) đến F(n)
        print(f"\n--- DÃY FIBONACCI TỪ F(1) ĐẾN F({n}) ---")
        for i in range(1, n + 1):
            print(f"F({i}) = {fibonacci_iterative(i)}", end="  ")
            if i % 5 == 0:  # Xuống dòng sau mỗi 5 số
                print()
        print()

    except ValueError:
        print("Lỗi: Vui lòng nhập một số nguyên hợp lệ!")


# Gọi hàm main khi chạy chương trình
if __name__ == "__main__":
    main()
