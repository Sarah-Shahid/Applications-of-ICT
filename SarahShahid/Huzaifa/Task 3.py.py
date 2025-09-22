marks = int(input("Enter your marks:"))
grade = "h"
if marks>=90 and marks<=100:
    grade='A'
elif marks>=75 and marks<90: #elif can be skipped if your condition is true in IF
    grade='B'
elif marks>=60 and marks<75:
    grade='C'
elif marks<50:
    grade='F'
    print("Grade: ", grade)            
    
else:
    print("invalid")

print ('Grade: ',grade)    