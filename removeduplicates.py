s=str(input("enter the string"))
s1=""
for i in s:
    if i not in s1:
        s1+=i
print(s1)