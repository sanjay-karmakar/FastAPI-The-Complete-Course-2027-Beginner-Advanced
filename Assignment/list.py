"""
List are a collection of data
"""

my_list = [20, 2, 35, 4, 5]
print(my_list)	# [20, 2, 35, 4, 5]

my_list.append(1000)
print(my_list)	# [20, 2, 35, 4, 5, 1000]

my_list.insert(2, 200)
print(my_list)	# [20, 2, 200, 35, 4, 5, 1000]

my_list.remove(4)
print(my_list)	# [20, 2, 200, 35, 5, 1000]

my_list.pop(2)
print(my_list)	# [20, 2, 35, 5, 1000]

my_list.sort()
print(my_list)	# [2, 5, 20, 35, 1000]