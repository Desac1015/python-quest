# Grade calculator
# Lesson 2 - Python Quest

score = int(input("Enter your score here (0 - 100): "))

if score > 100 or score < 0:
    print("Invalid score")
elif score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")
