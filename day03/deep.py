def is_answer_to_life(raw_answer):
    
    answer = raw_answer.strip().lower()
    
    if answer == "42" or answer=="forty-two" or answer=="forty two":
         return "YES"
    else:
         return "NO"

#print(is_answer_to_life("forty two"))

assert is_answer_to_life("42") == "YES"
assert is_answer_to_life("Forty-two") == "YES"
assert is_answer_to_life("forty two") == "YES"
assert is_answer_to_life("50") == "NO"

 
 
