department = "Production"
base_hours = 8
ot_hours = 2.5
hourly_rate = 12.5

total_hours = base_hours + ot_hours
ot_pay = ot_hours * hourly_rate * 1.5
regular_pay = base_hours * hourly_rate
total_pay = regular_pay + ot_pay

print(f"Department: {department}")
print(f"Total Hours Worked: {total_hours}")
print(f"Overtime Pay: RM{ot_pay:.2f}")
print(f"Total Pay: RM{total_pay:.2f}")
