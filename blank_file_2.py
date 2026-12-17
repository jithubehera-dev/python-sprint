def total(price, qty):
    return price*qty

assert total(500, 3) == 1500


def welcome(text):
    clear_text = text.strip().title()
    return f"welcome, {clear_text}!"

#print(welcome(" mAyA RaO "))

assert welcome(" mAyA RaO ") == "welcome, Maya Rao!"
assert welcome(" JIThU bEHeRA  ") == "welcome, Jithu Behera!"


def order_total(price, qty, discount):
    
    total_order = price * qty
    discount = total_order / discount 
    after_discount = total_order - discount 
    return after_discount


#print(order_total(500,3,10))

#assert order_total(500,3,10) == 1300.0


    
