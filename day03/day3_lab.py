# CALCULATE SHIPPING 
def calculate_shipping(order_amount, member_tier):
    member_tier = member_tier.strip().lower()
    if member_tier == "gold" or member_tier == "platinum":
        return 0
    elif order_amount >= 500:
        return 0
    elif order_amount >= 200 and order_amount < 500:
        return 40
    else:
        return 80
    #return member_tier , order_amount

print(calculate_shipping(150, "GolD"))
print(calculate_shipping(500, "basic"))
print(calculate_shipping(200, "basic"))
print(calculate_shipping(499, "basic"))
print(calculate_shipping(199, "basic"))

