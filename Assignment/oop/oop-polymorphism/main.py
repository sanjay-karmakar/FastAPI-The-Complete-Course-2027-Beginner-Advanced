class Animal:
	def talk(self):
		print("Does not make a sound")

class Dog(Animal):
	def talk(self):
		print("Bark!")

class Bird(Animal):
	def talk(self):
		print("Chirp!")

class Lion(Animal):
	def talk(self):
		print("Roar!")


zoo: Animal = []

dog = Animal()
dog2 = Dog()
bird = Bird()
lion = Lion()

zoo.append(dog)
zoo.append(dog2)
zoo.append(bird)
zoo.append(lion)

for animal in zoo:
	animal.talk()