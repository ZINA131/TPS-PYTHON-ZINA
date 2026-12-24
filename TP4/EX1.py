#q1
n = int(input())
s = 0
for d in range(1, n):
    if n % d == 0:
        s += d
if s == n:
    print("Nombre parfait")
else:
    print("Pas un nombre parfait")

#q2
N = int(input())
for n in range(1, N + 1):
    s = 0
    for d in range(1, n):
        if n % d == 0:
            s += d
    if s == n:
        print(n)