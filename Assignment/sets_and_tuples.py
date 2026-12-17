"""
Sets are similar to list but are unordered and cannot contain duplicates
Use curly brackets
"""

my_sets = {1, 2, 3, 4, 5, 1, 2}
print(my_sets)		# {1, 2, 3, 4, 5}
print(len(my_sets))	# 5

for x in my_sets:
	print(x)
# 5
# 1
# 2
# 3
# 4
# 5

my_sets.discard(3)
print(my_sets)	# {1, 2, 4, 5}

my_sets.add(10)
print(my_sets)	# {1, 2, 4, 5, 10}

my_sets.update([7, 8])
print(my_sets)	# {1, 2, 4, 5, 7, 8, 10}

my_sets.clear()
print(my_sets)	# set()




# TUPLE
my_tuple = (1, 2, 3, 4, 5, 6)
print(my_tuple)		# (1, 2, 3, 4, 5, 6)
print(len(my_tuple)) # 6
print(my_tuple[1])	# 2