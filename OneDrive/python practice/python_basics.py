uptime = 99.95 
sla_thres = 99.9 
print("todays uptime was" ,uptime , "todays thrershold was ", sla_thres)


mon_uptime = 99.95
tues_uptime = 98.01
wed_uptime = 99.01
thurs_uptime = 98.99
fri_uptime = 98.97

avg_weekly_uptime = ( (mon_uptime +tues_uptime +wed_uptime + thurs_uptime + fri_uptime) / 5 )
print("the avergae weekly uptime was ", avg_weekly_uptime)

if avg_weekly_uptime >= 99.9: 
    print ("SLA met")
else: 
    print("SLA not met")

daily_uptime = [99.99, 100, 99.87, 99.99, 98.87]
print(daily_uptime[0])
print(len(daily_uptime))

for value in daily_uptime:
    if value >= 99.9: 
        print("sla passed")
    else: 
        print("sla failed")


failures = 0 

for uptime in daily_uptime: 
    if uptime <= 99.9: 
        failures += 1
    else:
        failures += 0 

print(failures)

sla_thresh= 99.99

def analyze_sla(uptime_vals, sla_threshold):
    fails= 0 
    total = 0 
    for uptime in uptime_vals: 
        total += uptime
        if uptime < sla_threshold: 
            fails += 1 

    average = total / len(uptime_vals)

    return(average, fails)

print(analyze_sla(daily_uptime, sla_thresh))

