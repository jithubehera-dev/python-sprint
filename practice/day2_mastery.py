



def seconds_to_dhms(total_seconds):
    days = total_seconds//86400
    remaining = total_seconds % 86400
    hours = remaining // 3600
    remaining_2 = remaining % 3600
    minutes = remaining_2 //60
    seconds = remaining_2 % 60
    return f"{days}d {hours}h {minutes}m {seconds}s"


#print(seconds_to_dhms(90061))






#calculate net salary

def calculate_net_salary(gross_salary,tax_percent=10,bonus=0):
    bonus_salary = gross_salary+bonus
    tax = (bonus_salary*tax_percent)/100
    final_salary = bonus_salary-tax
    return round(final_salary,2)

#print(calculate_net_salary(50000,0))



def build_employee_badge(raw_name,gross_salary,tax_percent=10,bonus=0):
    first,last = raw_name.strip().split()
    net = calculate_net_salary(gross_salary,tax_percent,bonus)
    return f"{last.title()}, {first.title()} | Net: {net:,.2f}"

#print(build_employee_badge("jithu behera",50000,))

assert seconds_to_dhms(90061) == "1d 1h 1m 1s"
assert calculate_net_salary(50000) == 45000.0
assert calculate_net_salary(50000,20,5000) == 44000.0
assert build_employee_badge("  aNiL  sHarma  ", 50000) == "Sharma, Anil | Net: 45,000.00"



