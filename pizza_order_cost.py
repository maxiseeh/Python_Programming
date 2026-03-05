# Pizza Order Cost Calculator

# Get user input
size = input("Enter pizza size (small or large): ").lower()
toppings = int(input("Enter number of toppings: "))
distance = float(input("Enter delivery distance in miles: "))

# Calculate base cost
if size == "small":
    base_cost = 8
elif size == "large":
    base_cost = 12

# Calculate topping cost
topping_cost = toppings * 1

# Calculate delivery fee
if distance <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (distance - 5) * 1

# Calculate total cost
total_cost = base_cost + topping_cost + delivery_fee

# Display result
print(f"Total cost: ${total_cost:.2f}")
