# age = 19;

# if age>=20:
#     print(f"You are allowed to vote because you are {age}")
# else:
#     print(f"Sorry You can't vote because you are {age}")


year = int(input("Enter the year : "))
if year%4==0:
    if year%100==0:
        if year%400==0:
            print("Leap Year")
        else:
            print("Not a Leap Year")
    else:
        print("Leap Year");
else:
    print("Not a Leap Year")