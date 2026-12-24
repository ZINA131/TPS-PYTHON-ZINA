appareil_1 = (72, 75, 78, 80)
appareil_2 = (74, 76, 79, 82)
print(appareil_1 == appareil_2)
toutes_mesures = appareil_1 + appareil_2
print(toutes_mesures)
print(appareil_1)
print(appareil_2)
moy_1 = sum(appareil_1) / len(appareil_1)
moy_2 = sum(appareil_2) / len(appareil_2)
print(moy_1, moy_2)
if moy_1 > moy_2:
    print("appareil_1")
elif moy_2 > moy_1:
    print("appareil_2")
else:
    print("Egalite")