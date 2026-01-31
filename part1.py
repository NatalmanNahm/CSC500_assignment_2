# Get the cost of the meal from the user
food_charge = float(input("Enter the charge for the food: $"))

# Calculate tip and tax
tip = food_charge * 0.18
sales_tax = food_charge * 0.07

# Calculate total
total = food_charge + tip + sales_tax

# Display results
print("\nMeal Cost Breakdown")
print("---------------------")
print("Food Charge:  ${:.2f}".format(food_charge))
print("Tip (18%):    ${:.2f}".format(tip))
print("Sales Tax (7%): ${:.2f}".format(sales_tax))
print("---------------------")
print("Total Amount: ${:.2f}".format(total))