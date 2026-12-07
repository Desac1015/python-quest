# Time splitter
# Lesson 1 - Python Quest

seconds_in = int(input("Enter seconds: "))

hour = seconds_in // 3600
time_left = seconds_in % 3600
minute = time_left // 60
second = seconds_in % 60

print(f"{hour} hours, {minute} minutes, {second} seconds")
