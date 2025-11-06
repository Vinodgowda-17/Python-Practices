class Student:
    def __init__(self):
        self.name = "Arjun"
        self.age = 24
    
    def display(self):
        print(self.name)
        print(self.age)
        self.marks = 24
        print(self.marks)
        print(self.location)

s1 = Student()
print(s1.name)
print(s1.age)
s1.location = "Banglore"
print(s1.location)
s1.display()
