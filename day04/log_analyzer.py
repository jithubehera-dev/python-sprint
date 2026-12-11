#LOG_ANALYZER

def analyze_server_logs(log_lines):
    total_valid = 0
    error_count = 0
    failing_endpoints = []
    for line in log_lines:
        parts = line.strip().split(":")
    if len(parts) != 3:
        continue
    status_str = parts[1].strip()
    endpoint = parts[2].strip()
    if not status_str.isdigit() or endpoint == "":
        continue
    status = int(status_str)
    total_valid += 1
    if total_valid == 0:
        return "zerodivisionerror"
    error_rate == 0.0:
        return "zerodivisionerror"
    else:
        return error_rate = round((error_count / total_valid) * 100, 1)
    
