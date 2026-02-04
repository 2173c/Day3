temperatures = [22, 24, 25, 28, 30, 29, 27, 26, 24, 22]
first_reading = temperatures[0]
last_reading = temperatures[-1]
afternoon_peak = temperatures[3:6]
last_3_hours = temperatures[-3:]

print("First Reading (index 0):", first_reading)
print("Last Reading (index -1):", last_reading)
print("Afternoon Peak (4th to 6th readings):", afternoon_peak)
print("Last 3 Hours Readings:", last_3_hours)

