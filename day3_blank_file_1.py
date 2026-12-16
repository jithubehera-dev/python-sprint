def age_group(age):
    if age < 0 or age > 130:
        return "invalid"
    elif age <13:
        return "child"
    elif age <20:
        return "teen"
    elif age <60:
        return "adult"
    else:
        return "senior"
        


assert age_group(-6) == "invalid"
assert age_group(5) == "child"
assert age_group(12) == "child"
assert age_group(13) == "teen"
assert age_group(19) == "teen"
assert age_group(20) == "adult"
assert age_group(59) == "adult"
assert age_group(60) == "senior"
assert age_group(12.5) == "child"
assert age_group(59.5) == "adult"
assert age_group(19.5) == "teen"

#   LEAP YEAR 

def is_leap(year):
    if (year % 4 == 0 and year % 100 != 0 ) or year % 400  == 0:
        return True 
    else:
        return False



assert is_leap(2024) ==  True
assert is_leap(1900) ==  False
assert is_leap(2000) ==  True 
assert is_leap(2023) == False


# POSITIVE AND NEGATIVE
def sign(n):
    if n > 0:
        return "positive"
    elif n < 0:
        return "negative"
    else:
        return "zero"

assert sign(8) == "positive"
assert sign(0) == "zero"
assert sign(-5) == "negative"
assert sign(-0.5) == "negative"

# LARGEST NUMBER

def largest(a,b,c):
    biggest = a
    if b > biggest:
        biggest = b
    if c > biggest:
        biggest  = c
    return biggest

assert largest(3,6,2) == 6
assert largest(-3,-6,-9) == -3
assert largest(7,7,2) == 7
    
    
