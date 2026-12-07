# seconds rebuild 
seconds = int(input("Enter thr seconds:"))

hour = 60*60

hours = seconds // hour 
remaining = seconds % hour 
minutes = remaining // 60
seconds = remaining % 60

print(f"{hours}h {minutes}m {seconds}s")


