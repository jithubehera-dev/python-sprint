# VALID TRIANGLE TYPE
def valid_triangle_type(a,b,c):
    if not a > 0 or  not b > 0 or  not c > 0 or a + b <= c or a + c <= b  or b + c <= a :
        return "invalid"
    elif a == b == c :
        return "equilateral"
    elif a == b or b ==  c or c == a:
        return "isosceles"
    elif a != b or b != c or c != a :
        return "scalene"

assert valid_triangle_type(1,2,3) == "invalid"
assert valid_triangle_type(5,5,5) == "equilateral"
assert valid_triangle_type(5,5,8) == "isosceles"
assert valid_triangle_type(3,4,5) == "scalene"
assert valid_triangle_type(-1,4,5) == "invalid"

# VALID PHONE 
def valid_phone_in(phone):
    phone = phone.strip()
    if not phone.startswith("+91-"):
        return False
    parts = phone.split("-")
    if len(parts[1]) == 10 and parts[1].isdigit() and parts[1].startswith(("6" , "7" , "8" ,"9")):
        return True
    else:
        return False
assert valid_phone_in("+81-8757903737") == False
assert valid_phone_in("+91-1234567890") == False
assert valid_phone_in("+91-6302143025") == True
assert valid_phone_in("+91-783668363") == False
assert valid_phone_in("+91-7836683063") == True


# VALID USERNAME
def valid_username(u):
    if len(u) < 4 or len(u) > 12 or not u[0].isalpha():
        return False
    
    if u.replace("_", "a").isalnum() and not u.endswith("_"):
        return True
    else:
        return False

assert valid_username("jithu_01") == True
assert valid_username("1jithu") == False
assert valid_username("qb") == False
assert valid_username("jithu_") == False
assert valid_username("jithu@01") == False


    
    
