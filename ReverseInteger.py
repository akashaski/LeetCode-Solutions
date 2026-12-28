
def reverse(x):
    INT_MAX = 2**31 - 1

    sign = -1 if x < 0 else 1
    x = abs(x)

    reversed_num = 0

    while x > 0:
        digit = x % 10

        if reversed_num > (INT_MAX - digit) // 10:
            return 0

        reversed_num = reversed_num * 10 + digit
        x //= 10

    return sign * reversed_num


# Test cases
print("Input: 123, Output:", reverse(123))
print("Input: -123, Output:", reverse(-123))
print("Input: 120, Output:", reverse(120))
print("Input: 1534236469, Output:", reverse(1534236469))
