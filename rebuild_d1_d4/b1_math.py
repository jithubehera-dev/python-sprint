# CAB FARE
def cab_fare(km,passengers):
    base_fare = 50
    per_km = km * 12
    subtotal = base_fare + per_km
    tax = subtotal * 18 / 100
    total_fare = subtotal + tax 
    per_passenger = total_fare  / passengers 
    return round(per_passenger,2)


print(cab_fare(10,2))
print(cab_fare(0,1))


# DAYS TO YMD
def days_to_ymd(total_days):
    years = total_days//365
    rem = total_days % 365
    months = rem // 30 
    days = rem % 30
    return years , months , days

print(days_to_ymd(400))
print(days_to_ymd(700))
print(days_to_ymd(25))


# MULTIPLE OF 7
def is_multiple_of_7(n):
    if n % 7 == 0 :
        return True 
    else:
        return False


print(is_multiple_of_7(21))
print(is_multiple_of_7(22))


# HUNDREDS DIGIT 

def hundreds_digit(n):
    thousand = n // 1000
    rem = n % 1000
    hundreds = rem // 100
    rem_b  = rem  % 100
    tens = rem_b // 10
    ones  =  rem_b % 10
    return hundreds

print(hundreds_digit(4829))
print(hundreds_digit(712))
print(hundreds_digit(50))


    
    
