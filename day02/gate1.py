def calc_tax(price,tax_rate = 18):
    tax = (price*tax_rate) // 100
    return tax 
    #print((price * tax_rate) // 100)


def split_invoice(item_price, install_months = 3, tax_rate = 18):
    tax = calc_tax(item_price, tax_rate)
    grand_total = item_price + tax
    per_month = grand_total // install_months
    final_extra = grand_total % install_months 
    return (f" Total: {grand_total} | per month: {per_month} | Extra: {final_extra}")

print(split_invoice(1000))
print(split_invoice(4,10,0))
print(split_invoice(1000,4,10))
