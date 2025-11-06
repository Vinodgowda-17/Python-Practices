class Student:
    def __init__(self): # After def space must be given
        self.name="Vinod"
        self.age=26
        self.marks=95
        self.location="Mysore"

    def study(self):
        print("Student is studying")

    def play(self):
        print ("Student is playing")

s1=Student()
s2=s1
s3=s2
s4=Student()
print(s1)
print(s2)
print(s3)
print(s4)

print (s1.name)
print (s2.name)
print (s3.name)
print (s4.name)

s1.name="Gowda"
print (s1.name)
print (s2.name)
print (s3.name)
print (s4.name) 

