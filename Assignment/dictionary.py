"""
Dictionaries
"""

user_data = {
	"name": "Sanjay",
	"age": 40
}
print(user_data)	# {'name': 'Sanjay', 'age': 40}

user_data2 = user_data.copy()
user_data2.pop("age")
print(user_data2)	# {'name': 'Sanjay'}