s=str(input("enter the string"))
l=s.split()
length=0
for i in l:
    if len(i)>length:
        length=len(i)
        word=i
print(word,length)