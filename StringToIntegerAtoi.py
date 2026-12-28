
def myAtoi(s):
    INT_MAX = 2**31 - 1
    INT_MIN = -(2**31)

    i = 0
    n = len(s)

    # Skip leading spaces
    while i < n and s[i] == ' ':
        i += 1

    # Check sign
    sign = 1

    if i < n and s[i] == '-':
        sign = -1
        i += 1
    elif i < n and s[i] == '+':
        i += 1

    # Convert digits
    num = 0

    while i < n and '0' <= s[i] <= '9':
        digit = ord(s[i]) - ord('0')

        num = num * 10 + digit
        i += 1

    num *= sign

    # Handle overflow
    if num > INT_MAX:
        return INT_MAX

    if num < INT_MIN:
        return INT_MIN

    return num


# Test cases
print("Input: 42, Output:", myAtoi("42"))
print("Input: -042, Output:", myAtoi(" -042"))
print("Input: 1337c0d3, Output:", myAtoi("1337c0d3"))
print("Input: 0-1, Output:", myAtoi("0-1"))
print("Input: words and 987, Output:", myAtoi("words and 987"))
print("Input: 91283472332, Output:", myAtoi("91283472332"))
