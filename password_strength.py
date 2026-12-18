# PASSWORD STRENGTH CHCECKER

def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    elif len(pw) >= 8 and any(c.isalpha() for c in pw) and any(c.isdigit() for c in pw) and any(c.isupper() for c in pw) and  any(c.islower() for c in pw):
        return "strong"
    else:
        return "medium"

assert password_strength("abc") == "weak"
assert password_strength("abcdefgh") == "medium"
assert password_strength("Abcdefg1")  == "strong"
assert password_strength("ABCDEFG1") == "medium"
assert password_strength("Babcdefg1") == "strong"
    
