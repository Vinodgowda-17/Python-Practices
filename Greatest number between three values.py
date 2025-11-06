class Greater:
    a=int(input("Enter value of a ")) #50
    b=int(input("Enter the value of b ")) #80
    c=int(input("Enter the value of c ")) #60
    if(a>b): #50>80
        if(a>c):
         print("a is greater") 
        else:
            print("c is greater")
    else:
        if(b>c): #80>60
            print("b is greater") 
        else:
            print("c is greater")   
