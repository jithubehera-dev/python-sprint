def greeting_payout(raw_greeting):
    raw = raw_greeting.strip().lower()
    if raw.startswith("hello"):
        return 0
    elif raw.startswith("h"):
        return 20
    else:
        return 100

#print(greeting_payout("Whats happening?"))
                                                
assert greeting_payout("Hello, Newman") == 0
assert greeting_payout("Hey") == 20
assert greeting_payout("How you doing?") == 20
assert greeting_payout("What's happening!") == 100 
