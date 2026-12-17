class Enemy:

	def __init__(self, type_of_enemy, health_points = 10, attack_damage = 1):
		self.type_of_enemy = type_of_enemy
		self.health_points = health_points
		self.attack_damage = attack_damage

	def talk(self):
		return f"I am {self.type_of_enemy}. Be prepared to fight!"

	def walk_forward(self):
		return f"{self.type_of_enemy} move closer to you."

	def attack(self):
		return f"{self.type_of_enemy} attack for {self.attack_damage} damage."