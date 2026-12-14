#BILL SPLITTER

def bill_split(bill,tip_percentage,people):
    tip = bill*tip_percentage/100
    total_bill = bill + tip
    per_person = total_bill / people
    return per_person

def main():
    
    bill = float(input("Enter the bill amount:"))
    tip = float(input("Enter the tip percentage"))
    people = int(input("Enter the number of people:"))
    share = bill_split(bill,tip,people)

    print(f"Each person pays: {share:.2f}")

main()
    
