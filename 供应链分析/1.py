class Animal:
    def speak(self):
        print("动物在叫！")
class Dog(Animal):
    def speak(self):
        return super().speak()
dog=Dog()
dog.speak()