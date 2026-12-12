def get_processing_fee(amount, fee_percent = 2):
    fee = (amount*fee_percent) // 100
    return fee
    

def loan_breakdown(principal, months =12):
    processing_fee = get_processing_fee(principal)
    total_payble = processing_fee + principal
    emi = total_payble // months
    month_remainder = total_payble % months
    return (f" fee: {processing_fee} | Monthly : {emi} | last month Extra:{month_remainder}")


print(loan_breakdown(20000))    
print(loan_breakdown(25000, 6))

    
    


    
