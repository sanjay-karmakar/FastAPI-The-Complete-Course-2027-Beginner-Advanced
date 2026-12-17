class Enemy:

	type_of_enemy: str
	health_points: int = 110
	attack_damage: int = 1

	def talk(self):
		return f"I am {self.type_of_enemy}. Be prepared to fight!"

	def walk_forward(self):
		return f"{self.type_of_enemy} move closer to you."

	def attack(self):
		return f"{self.type_of_enemy} attack for {self.attack_damage} damage."