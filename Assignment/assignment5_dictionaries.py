"""
- Create a for loop to print all keys and values
- Create a new variable vehicle2, which is a copy of my_vehicle
- Add a new key 'number_of_tires' to the vehicle2 variable that is equal to 4
- Delete the mileage key and value from vehicle2
- Print just the keys from vehicle2
"""
from builtins import print

my_vehicle = {
    "model": "Ford",
    "make": "Explorer",
    "year": 2018,
    "mileage": 40000
}

# Create a for loop to print all keys and values
for key,value in my_vehicle.items():
	print(f"Key: {key}, Value: {value}")


# Create a new variable vehicle2, which is a copy of my_vehicle
vehicle2 = my_vehicle.copy()

# Add a new key 'number_of_tires' to the vehicle2 variable that is equal to 4
vehicle2["number_of_tires"] = 4
print(vehicle2)		# {'model': 'Ford', 'make': 'Explorer', 'year': 2018, 'mileage': 40000, 'number_of_tires': 4}

# Delete the mileage key and value from vehicle2
vehicle2.pop("mileage")

# Print just the keys from vehicle2
print(vehicle2.keys())	# dict_keys(['model', 'make', 'year', 'number_of_tires'])

# OR
for key in vehicle2:
	print(f"Key: {key}")