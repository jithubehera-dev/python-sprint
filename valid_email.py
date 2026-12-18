# VALID EMAIL

def valid_email(s):
    if s.count("@") != 1:
        return False
    user , domain = s.split("@")
    if len(user) > 0 and "." in domain and not domain.startswith(".") and not domain.endswith("."):
        return True
    else:
        return False

assert valid_email("@jithu12.com") == False
assert valid_email("a@b.com") == True
assert valid_email("a@@b.com") == False
assert valid_email("ab.com") == False
assert valid_email("a.b@com") == False
assert valid_email("a@.com") == False

# VALID URL

def valid_url(url):
    if not url.startswith(("http://","https://")):
        return False
    if "." not in url or url.endswith("."):
        return False
    else:
        return True
      
assert valid_url("https://google.com") == True
assert valid_url("google.com") ==  False
assert valid_url("https://google.") == False
