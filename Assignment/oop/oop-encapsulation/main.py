from Enemy import *

enemy = Enemy('Zombie', 15, 3)

print(f"{enemy.get_type_of_enemy()} health points and can do attack {enemy.attack_damage}")

print(enemy.talk())