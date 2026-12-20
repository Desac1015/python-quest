# Biggest number
# Lesson 5 - Python Quest

def biggest_number(numbers):
    biggest = numbers[0]
    for n in numbers:
        if n > biggest:
            biggest = n
    return biggest

user_num = []
for i in range(5):
    user_num.append(int(input("Enter number: ")))

print(biggest_number(user_num))
