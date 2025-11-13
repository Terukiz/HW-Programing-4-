class Dog:
    
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def paw(self):
        print(f"{self.name} is put on your hand.")

my_dog = Dog('Test', 5)
your_dog = Dog('John Pork', 2)
his_dog =Dog('Tung Sahur', 1)
print(f"My dog name is {my_dog.name}.")
print(f"My dog age is {my_dog.age}.")
my_dog.paw()
print(f"\nYour dog name is {your_dog.name}.")
print(f"Your dog age is {your_dog.age}.")
your_dog.paw()
print(f"\nHis dog name is {his_dog.name}.")
print(f"His dog age is {his_dog.age}.")
his_dog.paw()