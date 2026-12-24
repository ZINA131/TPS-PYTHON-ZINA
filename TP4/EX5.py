#q1
n = int(input())
nb_chiffres = len(str(n))
s = 0
temp = n
while temp > 0:
    chiffre = temp % 10
    s += chiffre ** nb_chiffres
    temp //= 10
if s == n:
    print("Nombre d'Armstrong")
else:
    print("Pas un nombre d'Armstrong")

#q2
N = int(input())
for n in range(1, N + 1):
    nb_chiffres = len(str(n))
    s = 0
    temp = n
    while temp > 0:
        chiffre = temp % 10
        s += chiffre ** nb_chiffres
        temp //= 10
    if s == n:
        print(n)