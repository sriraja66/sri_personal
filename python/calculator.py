def calculator_add (a,operator,b):
    if a == 0 or b== 0:
        print("invalid input")
    if operator == "+":
        print(a+b)
    elif operator == "-":
        print(a-b)
    elif operator == "*":
        print(a*b)
    elif operator == "/":
        print(a/b)
    elif operator == "//":
        print(a//b)
    elif operator == "%":
        print(a%b)