log_line = "ERROR: Device timeout at node_23 in us-west-2"

# exercise 2:
# chceck in the log contains "error"
# Print: "alert" if it does and "okay" if it does not 

if "error" in log_line.lower(): 
    print("alert")
else: 
    print("okay")

parts= log_line.split(" ")

for part in parts: 
    if part == "node_23":
        print(part)



log_level = log_line.replace(":", " ")
print("this is the cleaned log", log_level)


logs = [
    "ERROR: Device timeout at node_23",
    "INFO: Health check passed on node_11",
    "WARNING: High latency on node_07",
    "ERROR: Packet loss detected at node_19"
]

# exercise 5: 
# loop through the logs 
# Count: Error,warning,info 

error = 0
warning= 0 
info = 0 

for log in logs:
    lower_log = log.lower()
    if "error:" in lower_log:
        error +=1   
    elif "warning:" in lower_log:
        warning += 1
    elif "info:" in lower_log:
        info += 1 

print(error, warning, info )


"I am going to make a branch about this"
    
