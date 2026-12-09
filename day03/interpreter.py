#INTERPRETER

def evaluate_expression(expression):
    x,y,z = expression.strip().split(" ")
    x = float(x)
    z = float(z)
    if y == "+" :
        return round(x+z,1)
    elif y == "-":
        return round(x-z,1)
    elif y == "*":
        return round(x*z,1)
    elif y == "/":
       return round(x/z,1)

#print(evaluate_expression("1 + 1"))

assert evaluate_expression("1 + 1") == 2.0
assert evaluate_expression("2 - 3") == -1.0
assert evaluate_expression("2 * 2") == 4.0
assert evaluate_expression("50 / 5") == 10.0
assert evaluate_expression(" 10 / 3 ") == 3.3

    
