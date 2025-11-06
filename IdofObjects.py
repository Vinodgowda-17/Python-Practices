class Student:
    def __init__(self):
        self.name="Vinod"
        self.age=21
        self.marks=95
        self.location="Mysore"

s1=Student()
s2=s1

print("Prove both the address variables s1 and s2 pointing to same object")

print("1st way to prove both the address variables s1 and s2 pointing to same object using address")

print(s1)
print(s2)

print("2nd way to prove both the address variables s1 and s2 pointing to same object using value stored inside object variables")

print(s1.name)
print(s2.name)
print(s1.age)
print(s2.age)

print("3rd way to prove both the address variables s1 and s2 pointing to same object using unique integer ID")

print(id(s1))
print(id(s2))

print("4th way to prove both the address variables s1 and s2 pointing to same object using IS operator")

print(s1 is s2)

print("1st way to prove both the address variables s1 and s2 pointing to same object using address")

s3=Student()

print("Prove that the address variables s1,s2 pointing to object 1 and s3 is pointing to object 2")

print("1st way to prove both the address variables s1 and s2 pointing to object 1 and s3 is pointing to object 2 using address")

print(s1)
print(s2)
print(s3)

print("2nd way to prove both the address variables s1 and s2 pointing to object 1 and s3 is pointing to object 2 using unique integer ID")

print(id(s1))
print(id(s2))
print(id(s3))

print("3rd way to prove both the address variables s1 and s2 pointing to object 1 and s3 is pointing to object 2 using IS operator")

print (s1 is s3)
print (s2 is s3)




