def square(n):
    return n*n

def cube(n):
     return n ** 3

def celsius_to_f(c):
    return (c*9/5)+32

def seconds_to_hms(total_seconds):
    hours = total_seconds // 3600
    remaining = total_seconds % 3600
    minute = remaining // 60
    seconds = remaining % 60
    return f"{hours}h {minute}m {seconds}s"

assert square(4) == 16
assert cube(3) == 27
assert celsius_to_f(100) == 212.0
assert seconds_to_hms(3725) == "1h 2m 5s"
assert seconds_to_hms(59) == "0h 0m 59s"


