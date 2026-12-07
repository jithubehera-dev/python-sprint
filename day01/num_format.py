# Loan calculator drill

loan = float(input("Enter your loan amount :"))
interest = float(input("Enter your interest percentage :"))

interest_amount = (loan * interest)/100

total_payble = round(loan+interest_amount)

emi = total_payble/12

print(f"Total payble : {total_payble:,.2f}")
print(f"Monthly EMI :{emi:.3f}")



