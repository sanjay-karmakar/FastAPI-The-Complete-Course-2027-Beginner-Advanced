class Enemy:

	def __init__(self, type_of_enemy, health_points = 10, attack_damage = 1):
		self.__type_of_enemy = type_of_enemy
		self.health_points = health_points
		self.attack_damage = attack_damage

	def get_type_of_enemy(self):
		return self.__type_of_enemy

	def set_type_of_enemy(self, type_of_enemy):
		self.__type_of_enemy = type_of_enemy


	def talk(self):
		return f"I am {self.__type_of_enemy}. Be prepared to fight!"

	def walk_forward(self):
		return f"{self.__type_of_enemy} move closer to you."

	def attack(self):
		return f"{self.__type_of_enemy} attack for {self.attack_damage} damage."