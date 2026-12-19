# VALID PAN
def valid_pan(pan):
    pan = pan.strip().upper()
    if len(pan) == 10 and pan[:5].isalpha() and pan[5:9].isdigit and pan[9].isalpha():
        return True 
    else:
        return False

assert valid_pan("ABCDЕ1234F") == True
assert valid_pan(" abcde1234f ") == True
assert valid_pan("ABCD12345F") == False
assert valid_pan("ABCDE12345”") == False
assert valid_pan("ABCDE123F”") == False
assert valid_pan("ABC1E1234F") == False
