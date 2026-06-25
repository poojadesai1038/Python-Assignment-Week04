square = lambda x: x ** 2

cube = lambda x: x ** 3

maximum = lambda a, b: a if a > b else b

even_odd = lambda n: "Even" if n % 2 == 0 else "Odd"

c_to_f = lambda c: (c * 9/5) + 32

print("Square of 5:", square(5))
print("Cube of 3:", cube(3))
print("Maximum of 10 and 20:", maximum(10, 20))
print("7 is:", even_odd(7))
print("25°C in Fahrenheit:", c_to_f(25))