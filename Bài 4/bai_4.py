import math


# Hàm kiểm tra số chính phương
def is_perfect_square(num):
    if num < 0:
        return False

    sqrt = math.isqrt(num)
    return sqrt * sqrt == num


# Hàm liệt kê các số chính phương nhỏ hơn n
def list_perfect_squares(n):
    perfect_squares = []

    for num in range(n):
        if is_perfect_square(num):
            perfect_squares.append(num)

    return perfect_squares


# Hàm chính
def main():
    print("=== Chương trình kiểm tra số chính phương ===\n")

    # Nhập số n từ bàn phím
    while True:
        try:
            n = int(input("Nhập một số nguyên dương n: "))
            if n <= 0:
                print("Vui lòng nhập một số nguyên dương!")
                continue
            break
        except ValueError:
            print("Nhập không hợp lệ! Vui lòng nhập một số nguyên.")

    # Liệt kê các số chính phương nhỏ hơn n
    result = list_perfect_squares(n)

    print(f"\nCác số chính phương nhỏ hơn {n}:")
    print(result)
    print(f"Tổng cộng có {len(result)} số chính phương")

    # Hiển thị từng số và căn bậc 2 của nó
    print("\nChi tiết:")
    for num in result:
        sqrt = math.isqrt(num)
        print(f"{sqrt}² = {num}")


if __name__ == "__main__":
    main()
