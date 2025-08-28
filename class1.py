#POLYMORPHISM
class cat:
    def sound(self):
        return "Meow"
    
class dog:
    def sound(self):
        return "Woof"
    
class bird:
    def sound(self):
        return "Chirp"
    
#FUNCTION TO DEMONSTRATE POLYMORPHISM
animals = [cat(), dog(), bird()] 
for animal in animals:
    print(animal.sound())