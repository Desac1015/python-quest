# Tip splitter
# Lesson 4 - Python Quest

def calculate_tip(bill, percent=15):
    return bill * percent / 100

b = float(input("Bill: "))
p = float(input("tip: "))


def split_bill(total, people):
    return total / people

n_p = int(input("How many people: "))
total = calculate_tip(b, p) + b



print(f"Tip: {calculate_tip(b, p):.2f}")
print(f"Total: {total:.2f}")
print(f"Each pays: {split_bill(total, n_p):.2f}")
