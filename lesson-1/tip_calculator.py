# Tip calculator
# Lesson 1 - Python Quest

bill_amount = float(input("Enter bill amount: $"))
tip_percent = float(input("Enter tip percent: "))
tip_amount = tip_percent / 100 * bill_amount
total_amount = tip_amount + bill_amount

print(f"Bill amount: ${bill_amount:.2f}")
print(f"Tip percent: {tip_percent}%")
print(f"Tip amount: ${tip_amount:.2f}")
print(f"Total: ${total_amount:.2f}")
