str = input("Enter a String: ")
i=0
new_str=""
while (i<=len(str)-1):
    data = str[i]
    asciivalue = ord(data)
    if (asciivalue>=65 and asciivalue<=90):
       new_str =new_str+data
    else:
        asciivalue = asciivalue-32
        data = chr(asciivalue)
        new_str = new_str+data
    i=i+1
print("The new string is:",new_str)
