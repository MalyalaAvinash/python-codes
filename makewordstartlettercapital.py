s=str(input("enter the string"))
#s=s.title()
#print(s)
s=s.capitalize()
w=s.split()
res=""
for i in w:
    cap=i[0].upper()+i[1:]
    res=res+" "+cap
print(res)