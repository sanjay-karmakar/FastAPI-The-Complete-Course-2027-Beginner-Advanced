"""
- Create a function that takes in 3 parameters(firstname, lastname, age) and
returns a dictionary based on those values
"""

def my_function(firstname, lastname, age):
	return {"firstname":firstname, "lastname":lastname, "age":age}


solution = my_function(firstname="John", lastname="Doe", age=40)
print(solution)