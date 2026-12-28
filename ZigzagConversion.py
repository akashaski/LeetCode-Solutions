def convert(s, numRows):
    if numRows == 1 or numRows >= len(s):
        return s

    rows = [""] * numRows
    current_row = 0
    direction = -1

    for char in s:
        rows[current_row] += char

        if current_row == 0 or current_row == numRows - 1:
            direction *= -1

        current_row += direction

    return "".join(rows)


# Test cases
s1 = "PAYPALISHIRING"
s2 = "PAYPALISHIRING"
s3 = "A"

print("Input:", s1, "Rows:", 3)
print("Output:", convert(s1, 3))

print("\nInput:", s2, "Rows:", 4)
print("Output:", convert(s2, 4))

print("\nInput:", s3, "Rows:", 1)
print("Output:", convert(s3, 1))
