marks = int (input ("Enter your marks: "))
#Defining grade here.
grade = 'S'

if marks >= 90 and marks <=100:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
elif marks <= 50: 
    grade = "F"
    print ("Grade: ", grade)

else:
     print ("No Result.")

print ("Grade: ", grade)

