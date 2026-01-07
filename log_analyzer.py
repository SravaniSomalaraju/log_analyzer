import re

ip_pattern = r'(\d{1,3}\.){3}\d{1,3}'
status_pattern = r'[45]\d{2}'   

unique_ips = set()
status_counter = {}
error_logs = []

with open("server_log.txt", "r") as log_file:
    for line in log_file:
    
        ip_match = re.search(ip_pattern, line)

        if ip_match:
            unique_ips.add(ip_match.group())

        status_match = re.search(status_pattern, line)

        if status_match:
            status_code = status_match.group()

            if status_code in status_counter:
                status_counter[status_code] += 1
            else:
                status_counter[status_code] = 1

            error_logs.append(line)


'''
summary report

'''
with open("log_summary.txt", "w") as report:
    report.write("LOG FILE SUMMARY REPORT\n")

    report.write(f"Total Unique IP Addresses: {len(unique_ips)}\n\n")

    report.write("HTTP Error Code Frequency:\n")
    for code, count in status_counter.items():
        report.write(f"  {code} : {count} times\n")

    report.write("Error Log Entries:\n")
    for log in error_logs:
        report.write(log + "\n")

print("log_summary.txt created successfully!")
