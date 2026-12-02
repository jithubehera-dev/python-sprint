bill = float(input("Enter your bill amount:"))
tip = float(input("Enter your tip percentage:"))
people = int(input("Enter number of people:"))
tip_amount= bill*tip/100
total_bill = bill+tip_amount
per_person = total_bill/people
print(f"Each person pays: {per_person:.2f}")




