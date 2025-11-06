str = input("Enter a String: ") #RAMU
i=0                             #0123
new_str=""
length = len(str)
while (i<length):  # (0<3(4-1))
    data = str[i]       # str[0] = R
    asciivalue = ord(data)  # ascii value of R is 82
    if (asciivalue>=65 and asciivalue<=90):
        asciivalue = asciivalue + 32
        char=chr(asciivalue)
        new_str =new_str+char
    elif (asciivalue>=97 and asciivalue<=122):
        asciivalue = asciivalue - 32
        char = chr(asciivalue)
        new_str = new_str + char
    else:
        new_str =new_str+data
    i=i+1
print("The new string is:",new_str)
