price = float(input("Enter the price :"))
qty = int(input("Enter the quantity :"))
total = round(price*qty)
tax = price*0.18

print(f"Total : {total:,.2f}")
print(f"Tax : {tax:.4f}")
