import math
history =[]
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b == 0:
        print("division by zero not possible")
    else:
        return a/b
def power(a,b):
    return a**b
def sqrt(a):
    return math.sqrt(a)
def percentage(a,b):
    return a/100 * b

# main program

while True:
    print("----Calculator-Pro----")

    op = input("Enter operation: ")
    if op == "history":
        print(history)
        for item in history:
            print(item)

    elif op == "sqrt":
        num1 = float(input("Enter first number: "))
        result = sqrt(num1)
        print(f"result = {result}")
        history.append(f"sqrt({num1}) = {result}")

    else:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if op == "+":
            result = add(num1 , num2)
            print(f"result = {result}")
            history.append(f"add({num1}, {num2}) = {result}")

        elif op == "-":
            result = sub(num1 , num2)
            print(f"result = {result}")
            history.append(f"sub({num1} , {num2} = {result}")

        elif op == "*":
            result = mul(num1 , num2)
            print(f"result= {result}")
            history.append(f"mul({num1} , {num2} = {result}")

        elif op == "/":
            if num2 == 0:
                print("division by zero not possible")
            else:
                result = div(num1, num2)
                print(f"result= {result}")
                history.append(f"div({num1} , {num2} = {result}")

        elif op == "%":
            result = percentage(num1, num2)
            print(f"result= {result}")
            history.append(f"percentage({num1} , {num2} = {result}")

        elif op == "sqrt":
            result = sqrt(num1)
            print(f"result= {result}")
            history.append(f"sqrt({num1} = {result}")

        else:
            print("Invalid operation")

    choice = input("Do you want to continue? (y/n): ")
    if choice.lower() == "n":
        print("Thankyou for using the program")
        break

