Num1 = float(input("Enter first number: "))
Operator = input("Enter your Operator (+, -, *, /): ")
Num2 = float(input("Enter second number: "))

if Operator == "+":
    print(Num1 + Num2)
elif Operator == "-":
    print(Num1 - Num2)
elif Operator == "*":
    print(Num1 * Num2)
elif Operator == "/":
    if Num2 == 0:
        print("Error: Cannot divide by zero")
    else:
        print(Num1 / Num2)
else:
    print("Invalid Operator")