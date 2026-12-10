#ORDER ROUTER

def calculate_shipping_quote(city_tier,order_amount,is_member = False):
    tier = city_tier.strip().lower()
    if order_amount <= 0:
        return 0.0
    elif is_member and order_amount>=500 :
       return 0.0
    elif tier == "metro":
        if order_amount >= 1000:
            return 0.0
        else:
            return 40.0
    elif tier == "tier2":
        if order_amount >= 1500:
            return 0.0
        else:
            return 70.0
    else:
        return 120.0


#print(calculate_shipping_quote("metro", 500))


assert calculate_shipping_quote("metro", -50) == 0.0
assert calculate_shipping_quote("Tier2", 900, True) == 0.0
assert calculate_shipping_quote("tier2",1500) == 0.0
assert calculate_shipping_quote("METRO",600,is_member = True) == 0.0
assert calculate_shipping_quote("rural",800) == 120.0
assert calculate_shipping_quote("Metro",600) == 40.0
