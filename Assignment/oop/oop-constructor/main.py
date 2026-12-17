from Enemy import *

enemy = Enemy('Zombie', 15, 3)

print(f"{enemy.type_of_enemy} has {enemy.type_of_enemy} health points and can do attack {enemy.attack_damage}")

big_zombie = Enemy('Big Zombie', 20, 100)
print(big_zombie.attack())