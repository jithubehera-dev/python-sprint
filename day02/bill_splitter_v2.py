def split_bill(bill,tip_percent=10,people=2):
    tip_amount = (bill*tip_percent)/100
    total_bill = bill+tip_amount
    per_person = total_bill/people
    return round(per_person,2)
def main():
    bill = float(input("Enter the bill amount:"))
    tip_percent = float(input("Enter the tip percentage:"))
    people = int(input("Enter the number of people:"))
    amount = split_bill(bill, tip_percent, people)
    print(f"Each person pays:{amount :.2f}")


assert split_bill(1000) == 550.0
assert split_bill(1200,10,4) == 330.0
assert split_bill(999.99,15,3) == 383.33

main()


