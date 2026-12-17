def split_bill(bill, tip_percent, people):
    tip = bill*tip_percent / 100
    total_bill = bill + tip
    if people <= 0:
        return "Invalid"
    per_person = total_bill / people
    return round(per_person,2)

#print(split_bill(200,12,5))
assert split_bill(200,10,0) == "Invalid"
assert split_bill(200, 12, 5) == 44.8
assert split_bill(100,5,20) == 5.25
print("ALL PASS")

