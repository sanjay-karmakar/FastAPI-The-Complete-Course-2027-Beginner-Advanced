from Enemy import *

class Zombie(Enemy):
	def __init__(self, health_points, attack_damage):
		super().__init__(
			type_of_enemy='Zombie',
			health_points=health_points,
			attack_damage=attack_damage)

	def talk(self):				# Method Overriding
		return f"*Grumbling*"

	def spread_disease(self):	# New Method
		return f"Zombie is trying to spread infection"