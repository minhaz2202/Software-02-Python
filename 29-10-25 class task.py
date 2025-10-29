#Baseclass
class Animal:
    def __init__(self, name, species="Unknown"):
        self.name = name
        self.species = species

    def make_sound(self):
        print(f"{self.name} the {self.species}: Some animal sound")

    def print_info(self):
        print(f"Name: {self.name}, Species: {self.species}")

#Subclasses
class Lion(Animal):
    def __init__(self, name):
        super().__init__(name, "Lion")

    def make_sound(self):
        print(f"{self.name} the Lion: Roar!")

class Elephant(Animal):
    def __init__(self, name):
        super().__init__(name, "Elephant")

    def make_sound(self):
        print(f"{self.name} the Elephant: Trumpet!")

class Snake(Animal):
    def __init__(self, name):
        super().__init__(name, "Snake")

    def make_sound(self):
        print(f"{self.name} the Snake: Hiss!")

# Zoo
class Zoo:
    def __init__(self):
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)

    def display_zoo_info(self):
        print(f"~~ZOO INFO~~")

        count = len(self.animals)
        print(f"Total animals in the zoo: {count}\n")
        print("Details:")

        for animal in self.animals:
            animal.print_info()

    def call_all_sounds(self):
        print(f"~~ANIMAL SOUNDS~~")
        # Calls all animal sounds
        for animal in self.animals:
            animal.make_sound()

# #Main program
if __name__ == "__main__":
    my_zoo = Zoo()

    my_zoo.add_animal(Lion("Mufasa"))
    my_zoo.add_animal(Elephant("Tantor"))
    my_zoo.add_animal(Snake("Kaa"))
    my_zoo.add_animal(Animal("Roger", "Penguin")) # Base class example

    my_zoo.display_zoo_info()
    my_zoo.call_all_sounds()