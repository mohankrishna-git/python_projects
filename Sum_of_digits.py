num = 1234
sum_digits = 0

while num > 0:
    digit = num % 10
    sum_digits += digit
    num //= 10

print(sum_digits)  # Output: 10
