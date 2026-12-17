'''
- Create a variable (grade) holding an integer between 0 - 100
- Code if, elif, else statements to print the letter grade of the number grade variable
Grades:
A = 90 - 100
B = 80 - 89
C = 70-79
D = 60 - 69
F = 0 - 59
'''

grade = int(input("Enter your marks: "))

if grade >= 90 and grade <= 100:
	print("A")
elif 80 <= grade <= 89:
	print("B")
elif 70 <= grade <= 79:
	print("C")
elif grade >= 60 and grade <= 69:
	print("D")
else:
	print("F")