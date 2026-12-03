class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age


    def write_persons_name(self):
        print(self.name, self.age)


matija = Person("Matija", 34)
matija.write_persons_name()

lara = Person("Lara", 36)
lara.write_persons_name()