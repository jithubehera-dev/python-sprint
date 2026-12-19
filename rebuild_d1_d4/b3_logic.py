# ELETRICITY BILL
def electricity_bill(units):
    if units < 0:
        return "invalid"
    if units >= 0 and units <= 100:
        charge = units*5
    elif units >= 101 and units <= 300:
        charge = units*8
    elif units > 300:
        charge = units*10
    return charge

assert electricity_bill(-5) == "invalid"
assert electricity_bill(0) == 0
assert electricity_bill(100) == 500
assert electricity_bill(101)  == 808
assert electricity_bill(300) == 2400
assert electricity_bill(301) == 3010
assert electricity_bill(105) == 840

# CAN FORM A BOX
def can_form_box(l,w,h):
    if l > 0 and w > 0 and h >0 and (l*w*h) >= 100:
        return True 
    else:
        return False
assert can_form_box(5,5,4) == True 
assert can_form_box(5,5,3) == False
assert can_form_box(0,10,20) == False
assert can_form_box(-2,10,10) == False
 
# CENTURY LEAP
def century_leap(year):
    if year % 400 == 0:
        return "century leap"
    elif year % 100 == 0  and not year % 400 == 0:
        return "century non leap"
    elif year % 4 == 0 and not year % 100 == 0:
        return "regular leap"
    else:
        return "common year"

assert century_leap(2000) == "century leap"
assert century_leap(1900) == "century non leap"
assert century_leap(2024) == "regular leap"
assert century_leap(2023) == "common year"
assert century_leap(2026) == "common year"
