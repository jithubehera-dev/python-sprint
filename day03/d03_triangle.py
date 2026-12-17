def triangle_check(a,b,c):
    if a > 0 and b > 0 and  c > 0 and a + b > c and b + c > a and a + c > b:
        return True
    else:
        return False

        
assert triangle_check(3,4,8) == False
assert triangle_check(1,2,3) == False
assert triangle_check(3,4,5) == True
assert triangle_check(-1,4,5) == False
assert triangle_check(0,4,5) == False
