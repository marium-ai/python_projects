import math

print("Simple Calculator (+  -  *  /  sqrt)")

op = input("Enter your operation: ")

if op in ["+", "-", "*", "/"]:
    valu1 = float(input("Enter your first value: "))
    valu2 = float(input("Enter your second value: "))

    if op == "+":
        print("Result:", valu1 + valu2)

    elif op == "-":
        print("Result:", valu1 - valu2)

    elif op == "*":
        print("Result:", valu1 * valu2)

    elif op == "/":
        if valu2 != 0:
            print("Result:", valu1 / valu2)
        else:
            print("Error: Division by zero is not allowed!")

elif op == "sqrt":
    valu = float(input("Enter a number: "))
    if valu >= 0:
        print("Result:", math.sqrt(valu))
    else:
        print("Error: Square root of negative number is not possible!")

else:
    print("Invalid operation, please try again!")
