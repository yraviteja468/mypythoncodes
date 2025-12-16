class Dog:
    def speak(self):
       return "dog says Bark"
class Cat:
    def speak(self):
       return "cat says Meow"
class robat:
    def speak(self):
        return "robat says 8beep boop"
def mak_sound(animal):
    print(animal.speak())
mak_sound(Dog())
mak_sound(Cat())
mak_sound(robat())