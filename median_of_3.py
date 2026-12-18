# MEDAIN OF THREE 
def median_of_three(a,b,c):
    if b <= a <= c or c <= a <= b:
        return a
    elif a <= b <= c or c <= b <= a:
        return b
    else:
        return c
        
#print(median_of_three(4,8,6))
assert median_of_three(5,3,9) == 5
assert median_of_three(3,1,2) == 2
assert median_of_three(5,5,1) == 5
assert median_of_three(7,3,9) == 7
