while True:
    x = int(input("Enter a number: "))
    y = int(input("Enter another number: "))
    z = input("Enter operation (+, -, *, /): ")
    if z == "+":
        r = x + y
    elif z == "-":
        r = x - y
    elif z == "*":
        r = x * y
    elif z == "/":
        r = x / y
    else:
        r = "Invalid operation"

    print(r)

    again = input("Do you want to calculate again? (y/n): ").lower()
    if again != "y":
        break
