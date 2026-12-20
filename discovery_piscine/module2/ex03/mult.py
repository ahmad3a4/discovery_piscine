x = float(input("Enter a number: "))
z = float(input("Enter a second number: "))
number = x * z

print(f"{x} * {z} = {number}")

if number < 0:
    print("negative")
elif number == 0:
    print("zero")
else:
    print("positive")
