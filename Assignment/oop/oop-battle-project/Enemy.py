class Enemy:
	def __init__(self, type_of_enemy, health_points, attack_damage):
		self.__type_of_enemy = type_of_enemy
		self.health_points = health_points
		self.attack_damage = attack_damage

	def get_type_of_enemy(self):
		return self.__type_of_enemy

	def talk(self):
		return f"I am an enemy"

	def attack(self):
		return f"{self.__type_of_enemy} attack for {self.attack_damage} damage"

	def walk_forward(self):
		return f"{self.__type_of_enemy} move closer to you."
