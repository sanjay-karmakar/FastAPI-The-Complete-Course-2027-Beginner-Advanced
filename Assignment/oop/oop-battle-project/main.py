from Zombie import *
from Ogre import *

zombie = Zombie(10, 1)

print(zombie.get_type_of_enemy())	# Zombie
print(zombie.talk())	# *Grumbling*
print(zombie.spread_disease())	# Zombie is trying to spread infection

print(f"-----")

ogre = Ogre(20, 3)

print(ogre.get_type_of_enemy())	# Ogre
print(ogre.talk())	# Ogre is slamming hands all around.

print(f"-----")

# Zombie has 10 health points and can do attack of 1
print(f"{zombie.get_type_of_enemy()} has {zombie.health_points} health points and can do attack of {zombie.attack_damage}")

#Ogre has 20 health points and can do attack of 3
print(f"{ogre.get_type_of_enemy()} has {ogre.health_points} health points and can do attack of {ogre.attack_damage}")