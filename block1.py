#Bill splitter

def split_bill(bill, tip_pct, people):
    if people <= 0:
        return 0.0
    tip = bill * tip_pct /100
    total_bill = bill + tip
    per_person = total_bill / people
    return round (per_person,2)

assert split_bill(500,15,4) == 143.75
assert split_bill(1000,0,5) == 200.00
assert split_bill(1500,5,0) == 0.0


#seconds to hms

def seconds_to_hms(total_sec):
    hours = total_sec //3600
    rem = total_sec % 3600
    minutes = rem // 60
    seconds = rem % 60
    return f"{hours} h {minutes} m {seconds} s"

assert seconds_to_hms(3725) == "1 h 2 m 5 s"
assert seconds_to_hms(60) == "0 h 1 m 0 s"
assert seconds_to_hms(0) == "0 h 0 m 0 s"

#Name formatting 

def format_greet(raw_name):
    clear_name = " ".join(raw_name.split()).title()
    return f"Hello, {clear_name}!"

assert format_greet(" aNITA rAO ") == "Hello, Anita Rao!"
assert format_greet("  rAVI kUmAr") == "Hello, Ravi Kumar!"
assert format_greet("mAYa rAO  ") == "Hello, Maya Rao!"
