# Grade function
# Lesson 4 - Python Quest

def letter_grade(score):
    if  score > 100 or score < 0:
        return ("Invalid score")
    if score > 89:
        return "A"
    if score > 79:
        return "B"
    if score > 69:
        return "C"
    if score > 59:
        return "D"
    else:
        return "F"
        
    
while True:    
    ask_score = int(input("Score: "))




    grade = letter_grade(ask_score)
    print(grade)
