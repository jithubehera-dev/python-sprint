# CLEAN USERNAME
def greet_user(raw_name):
    #raw_name  = "rAVi kumar"
    clear_name = raw_name.strip().title()
    return f"Hello, {clear_name}!"

print(greet_user("RaVi kUMaR  "))


def square(n):
    square = n*n
    return square

print(square(4))


def cube(n):
    cube = n**3
    return cube
print(cube(4))

def seconds_to_hms(seconds):
    hours = seconds //3600
    rem = seconds%3600
    minutes = rem//60
    seconds = rem%60
    return f"{hours} h {minutes} m {seconds} s "
    
print(seconds_to_hms(3725))


def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False

print(is_even(10))
print(is_even(9))


def last_digit(n):
    n = n % 10
    return n 
print(last_digit(472))


    



