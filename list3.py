list=[1,2,3,4,5,6,1,3,4,5,6,2,7]
my_list=[]
for i in list:
    if i not in my_list:
        my_list.append(i)
print(my_list)