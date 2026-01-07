def is_palindrome(s):
    rev = ""
    for ch in s:
        rev = ch + rev
    return s == rev

print(is_palindrome("level"))  # True
