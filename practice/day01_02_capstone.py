def format_client_name(raw_name):
    first,last = raw_name.strip().split()
    return f"{last.title()}, {first.title()}"

#print(format_client_name("rAVI   kuMaR"))




def calculate_project_quote (hours,hourly_rate=500,gst_percent=18):
    subtotal = hours*hourly_rate
    gst = (subtotal*gst_percent)/100
    total = subtotal+gst
    return round(total,2)

#print(calculate_project_quote(2))
assert format_client_name("  rAVI   kUMAr  ") == "Kumar, Ravi"
assert calculate_project_quote(10) == 5900.0
assert calculate_project_quote(10, 1000, 10) == 11000.0
