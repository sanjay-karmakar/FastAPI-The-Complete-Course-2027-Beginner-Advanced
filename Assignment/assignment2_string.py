'''
String Assignment we will do together:

Ask the user how many days until their birthday
and print an approx number of weeks until their birthday

Weeks is = 7 days

decimals within the return is allowed..
'''

days_left = input("How many days until their birthday? ")
weeks_left = int(days_left) / 7
print(f"{round(weeks_left, 2)} weeks left")