def is_palindrome(value):
    value = str(value)

    if value == value[::-1]:
        print(value, "→ Palindrome")
    else:
        print(value, "→ Not Palindrome")

is_palindrome(121)

is_palindrome("madam")

is_palindrome(123)
is_palindrome("hello")

