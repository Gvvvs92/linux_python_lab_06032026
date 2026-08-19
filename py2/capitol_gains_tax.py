print("Running.. Py2")

# Define profit using a variable
capital_gains = int(input("enter you profit"))

# Use a conditional to apply the tax rate
if capital_gains <= 44625:
  tax_rate = 0.0  # 0% tax for lower income
elif capital_gains <= 492300:
  tax_rate = 0.15  # 15% tax for middle income
else:
  tax_rate = 0.20  # 20% tax for high income

# Use an operator (*) to calculate total tax owed
tax_owed = capital_gains * tax_rate

print(f"Total tax owed: ${tax_owed}")
