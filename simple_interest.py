principle = float(input("Enter principle amount:"))
rate = float(input("Enter rate of interest:"))
time = float(input("Enter time in years:"))

simple_interest = (principle * rate *time) /100

print("Principle :" , principle)
print("Rate:" , rate)
print("Time:" , time)
print("Simple Interest:" , simple_interest)