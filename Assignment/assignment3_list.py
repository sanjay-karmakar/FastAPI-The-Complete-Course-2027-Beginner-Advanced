"""
- Create a list of 5 animals called zoo
- Delete the animal at the 3rd index.
- Append a new animal at the end of the list
- Delete the animal at the beginning of the list.
- Print all the animals
- Print only the first 3 animals
"""

zoo = ["Tiger", "Lion", "Elephant", "Deer", "Zebra"]
print(zoo)	# ['Tiger', 'Lion', 'Elephant', 'Deer', 'Zebra']

print(zoo.pop(3))	# Deer
print(zoo) 	# ['Tiger', 'Lion', 'Elephant', 'Zebra']

print(zoo.append("Horse"))
print(zoo) 	# ['Tiger', 'Lion', 'Elephant', 'Zebra', 'Horse']

print(zoo.pop(0))	# ['Lion', 'Elephant', 'Zebra', 'Horse']

print(zoo)	# ['Lion', 'Elephant', 'Zebra', 'Horse']

print(zoo[0:3])	# ['Lion', 'Elephant', 'Zebra']