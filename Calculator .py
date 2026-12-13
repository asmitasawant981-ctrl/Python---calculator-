def calculator():
    print("Simple Calculator")
    a = float(input("Pehla number: "))
    op = input("Operator (+, -, *, /): ")
    b = float(input("Doosra number: "))

    if op == "+":
        print("Result:", a + b)
    elif op == "-":
        print("Result:", a - b)
    elif op == "*":
        print("Result:", a * b)
    elif op == "/":
        if b != 0:
            print("Result:", a / b)
        else:
            print("Error: zero se divide nahi kar sakte")
    else:
        print("Galat operator")

calculator() 
