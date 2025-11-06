class Demo:
    x=1000
    def __init__(self):
        self.a=10
        self.b=20
d1=Demo()
print(d1.a)
print(d1.b)
print(d1.x) #accessing the static variable with the help of address variables
d2=Demo()
d2.x=300
print(d2.x) # output is 300
print(d1.x) #output is 1000