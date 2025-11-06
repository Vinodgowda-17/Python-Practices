class Student:
    def __init__(self):
        self.name="Vinod"
        self.age=26
        self.marks=95
        self.location="Mysore"

    def study(self):
        print("Student is studying")

    def play(self):
        print ("Student is playing")

s1=Student()
print(s1)
print(s1.name)
print(s1.age)
print(s1.marks)
print(s1.location)
s1.study()
s1.play()
