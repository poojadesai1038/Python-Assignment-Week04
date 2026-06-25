def is_armstrong(num):
    digits = len(str(num))
    total = sum(int(digit) ** digits for digit in str(num))

    if total == num:
        print(num, "→ Armstrong Number")
    else:
        print(num, "→ Not an Armstrong Number")

is_armstrong(153)
is_armstrong(123)