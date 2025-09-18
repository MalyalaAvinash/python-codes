x=int(input("enter the position of the second elephant"))
if x%5==0:
    print(x//5," steps are required to reach the elephant")
else:
    steps=x//5
    steps=steps+1
    print(steps,"steps are required to reach the elephant")