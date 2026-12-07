# Ticket pricer
# Lesson 2 - Python Quest

#ticket Pricer

ask_age = int(input("Enter age here: "))
check_tuesday = input("Is it tuesday (yes / no) ").lower().strip()
age_3 = 0
age_10 = 8
age_13 = 12
age_65 = 9

if ask_age < 5:
    check_tuesday = True
    print(f"${age_3}")
elif ask_age <= 12:
    if check_tuesday == "yes":
        discount = age_10 - 2
        print(f"${discount}")
    if check_tuesday == "no":
        print(f"${age_10}")
elif ask_age <= 64:
    if check_tuesday == "yes":
        discount = age_13 - 2
        print(f"${discount}")
    if check_tuesday == "no":
        print(f"${age_13}")
elif ask_age >= 65:
    if check_tuesday == "yes":
        discount = age_65 - 2
        print(f"${discount}")
    if check_tuesday == "no":
        print(f"${age_65}")
else:
    print("That is an invalid age")
