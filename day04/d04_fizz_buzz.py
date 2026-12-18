# FIZZ BUZZ 
def fizz(n):
    if n % 15 == 0:
        return "fizzbuzz"
    elif n % 3 == 0:
        return "fizz"
    elif n %  5 == 0:
        return "buzz"
    else:
        return n

assert fizz(15) == "fizzbuzz"
assert fizz(9) == "fizz"
assert fizz(10) == "buzz"
assert fizz(7) == 7
