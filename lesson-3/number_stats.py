# Number stats
# Lesson 3 - Python Quest

numbers = []
count = 0
total = 0

while True:
    try:
      
        ask_num = (input("Enter number or 'done': ").lower().strip())
        
    
        if ask_num == "done":
            break
            
        numbers.append(int(ask_num))
        count = count + 1         
        total += int(ask_num)
        average = total / count
        largest = max(numbers)
    
    except ValueError:
        print("Enter a valid number")
                
if count != 0:
    print(f"\nCount: {count}\n")
    print(f"\nSum: {total}\n")
    print(f"\nAverage: {average:.2f}\n")
    print(f"\nLargest: {largest}")
else:
    print("No numbers entered")
