s=str(input("enter the string"))
#s=s.replace(" ","-")
#print()
#second method
s1=""
for i in s:
    if i.isspace():
        s1+='-'
    else:
        s1+=i
print(s1)