nom1 = input()
age1 = int(input())
nom2 = input()
age2 = int(input())
nom3 = input()
age3 = int(input())
if age1 >= age2 and age1 >= age3:
    print(nom1)
elif age2 >= age1 and age2 >= age3:
    print(nom2)
else:
    print(nom3)