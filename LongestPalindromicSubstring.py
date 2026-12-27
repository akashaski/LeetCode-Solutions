
def longestPalindrome(s):
    result = ""

    for i in range(len(s)):

        # Odd length palindrome
        left, right = i, i

        while left >= 0 and right < len(s) and s[left] == s[right]:
            if right - left + 1 > len(result):
                result = s[left:right + 1]

            left -= 1
            right += 1

        # Even length palindrome
        left, right = i, i + 1

        while left >= 0 and right < len(s) and s[left] == s[right]:
            if right - left + 1 > len(result):
                result = s[left:right + 1]

            left -= 1
            right += 1

    return result


# Test cases
s1 = "babad"
s2 = "cbbd"
s3 = "racecar"

print("Input:", s1, "Output:", longestPalindrome(s1))
print("Input:", s2, "Output:", longestPalindrome(s2))
print("Input:", s3, "Output:", longestPalindrome(s3))
