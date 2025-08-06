#Input
num_1 = float(input("Enter the first number: "))
operand = input("Enter an operand (+, *, -,  /): ")
num_2 = float(input("Enter the second number: "))

#condition check for the inputs
if operand == "+":
    result = num_1 + num_2
    print(f"{num_1} + {num_2} = {result}")
elif operand == "*":
    result = num_1 * num_2
    print(f"{num_1} * {num_2} = {result}")
    
elif operand == "-":
    result = num_1 - num_2
    print(f"{num_1} - {num_2} = {result}")

elif operand == "/":
    if num_2 != 0:
        result = num_1 / num_2
        print(f"{num_1} / {num_2} = {result}")
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operand.")
