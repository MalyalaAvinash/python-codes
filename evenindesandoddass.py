#l=[1,2,3,4,5,6,7,8,9,10,12,12,13,14]
#l1=[]
#l2=[]
#for i in l:
#    if i%2==0:
#        l1.append(i)
#    else:
#        l2.append(i)
#l1.reverse()
#result=l1+l2
#print(result)
l=[1,2,3,4,5,6,7,8,9,10,12,13,14]
l1=[]
for i in l:
    if i%2!=0:
        l1.append(i)
    else:
        l1.insert(0,i)
print(l1)
 
 


