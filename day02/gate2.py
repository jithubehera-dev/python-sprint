
#SENSOR LOG 

def parse_sensor_log(log_entry, offset=10):
    parts = log_entry.split(":")
    sensor_id = parts[0].strip().lower()
    temp = float(parts[1])
    calibrated_temp = offset + temp
    return sensor_id , calibrated_temp

sensor,calibrated = parse_sensor_log("  tEmP_sEnSoR_01 : 34.8")
sensor_2,calibrated_2= parse_sensor_log("  hUmIdItY_02 : 60.5  ", -5)
print(f"Sensor: {sensor} | Calibrated: {calibrated}")
print(f"Sensor: {sensor_2} | Calibrated: {calibrated_2}")



    
    
