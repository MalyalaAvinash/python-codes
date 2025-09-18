s=str(input("enter the string"))
vowels=0
cons=0
v="aeiouAEIOU"
for char in s:
    if char in v:
        vowels+=1
    else:
        cons+=1
print(vowels,"vowels")
print(cons,"cons")