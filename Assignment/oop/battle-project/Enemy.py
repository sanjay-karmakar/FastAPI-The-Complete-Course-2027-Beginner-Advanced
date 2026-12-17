class Enemy:
	def __init__(self, type_of_enemy, health_points, attack_damage):
		self.__type_of_enemy = type_of_enemy
		self.health_points = health_points
		self.attack_damage = attack_damage

	def get_type_of_enemy(self):
		return self.__type_of_enemy

	def talk(self):
		print(f"I am an enemy!")

	def walk_forward(self):
		print(f"{self.__type_of_enemy} move closer to you!")

	def special_attack(self):
		print(f"Enemy has no special attack!")

	def special_attack(self):
		print(f"Enemy has no special attack.")

	def attack(self):
		print(f"{self.__type_of_enemy} attacks for {self.attack_damage} damage!")