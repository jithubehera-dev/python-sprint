def total(price, qty):
    result = price*qty
    return result

assert total(500,4) == 2000
assert total(500,3) == 1500
assert total(100,6) == 600

def welcome(raw_name):
    clear_name = " ".join(raw_name.split()).title()
    return f"Welcome, {clear_name}!"

assert welcome("  MaYa   rAO  ") == "Welcome, Maya Rao!"
assert welcome("  jIThU bEHErA    ") == "Welcome, Jithu Behera!"

def order_total(price, qty, discount):
    result = price*qty
    discount_amount = result*discount/100
    total_order = result - discount_amount
    return total_order
    
#message = f"Total:" {order_total(500,3,10):,.2f}"
message = f"Total: Rs {order_total(500,3,10):,.2f}"

assert message == "Total: Rs 1,350.00"
assert order_total(500,3,10) == 1350.0
assert order_total(999.5,2,0) == 1999.0
assert order_total(200, 2, 50) == 200.0

def seconds_to_dhms(seconds):
    days = seconds//86400
    rem = seconds%86400
    hours = rem // 3600
    rem_sec = rem % 3600
    minutes = rem_sec //60
    seconds_left  = rem_sec % 60
    return f"{days} d {hours} h {minutes} m {seconds_left} s"

assert seconds_to_dhms(90061) == "1 d 1 h 1 m 1 s"
assert seconds_to_dhms(1) ==  "0 d 0 h 0 m 1 s"
assert seconds_to_dhms(59) == "0 d 0 h 0 m 59 s"
assert seconds_to_dhms(3700) == "0 d 1 h 1 m 40 s"


    
def is_multiple(n,k):
    result = n % k == 0
    return result

assert is_multiple(10,5) == True
assert is_multiple(10,3) == False
assert is_multiple(0,7) == True
