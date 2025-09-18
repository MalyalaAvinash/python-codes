age=int(input("enter the age of the person"))
if age<18:
    print("not allowed")
else:
    if age>=75:
        print("risk for your life")
    elif age>=45 and age<75:
        print("panic attack")
    elif age>=25 and age<45:
        print("dont make newsense")
    else:
        print("dont scream")