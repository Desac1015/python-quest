# Grade book
# Lesson 5 - Python Quest

def average(numbers):
    total = 0
        
    for num in numbers:
        total += num
    return total / len(numbers)


num_score = int(input("How many scores: "))

grades = []
while True:
    if num_score == 0:
        print("No scores")
        break
    else:
        for i in range(num_score):
            grades.append(float(input("Enter grades: ")))
        
        print(f"Scores {grades}: Average: {average(grades):.1f}, Highest {max(grades):.1f}, Lowest {min(grades):.1f} ")
        break
