def seconds_to_hms(total_seconds):
    hours = total_seconds // 3600
    remaining = total_seconds % 3600
    minutes = remaining // 60
    seconds = remaining % 60
    return f"{hours}h {minutes}m {seconds}s"

#print(seconds_to_hms(3725))


def split_bill(price, tip_percent, people):
    tip_amount = (price*tip_percent)/100
    total_bill = price + tip_amount
    per_person = round(total_bill/people,2)
    return round(per_person, 2)
            
    #return f"Each person pays:{per_person:.2f}"


#print(split_bill(1200,10,4))


                                    
assert seconds_to_hms(3725) == "1h 2m 5s"
assert split_bill(1200,10,4) == 330.00
