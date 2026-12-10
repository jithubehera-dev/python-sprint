

def summarize_orders(raw_orders):
    total_revenue = 0.0
    for record in raw_orders:
        
        parts = record.strip().split(":")
        if len(parts) !=3:
           continue
        qty_str = parts[1].strip()
        price_str = parts[2].strip()
        if not (qty_str.lstrip("-").replace(".", "", 1).isdigit() and price_str.replace(".", "", 1).isdigit()):
            continue
                   
        qty_str = float(parts[1])       
        price_str = float(parts[2])
        if qty_str <= 0:
            continue
        total_revenue+= qty_str * price_str
        
    return round(total_revenue,2)

#print(summarize_orders(["ITEM1:2:150.0", "ITEM2:0:50.0", "ITEM3:3:100.0"]))



assert summarize_orders(["ITEM1:2:150.0", "ITEM2:0:50.0", "ITEM3:3:100.0"]) == 600.0
assert summarize_orders(["ITEM1:0:150.0", "ITEM2:0:50.0", "ITEM3:0:100.0"]) == 0.0
assert summarize_orders([]) == 0.0
assert summarize_orders(["corrupt_line", "ITEM1:0", "ITEM1:abc:100"]) == 0.0
assert summarize_orders(["BOOK:3:19.99"]) == 59.97


