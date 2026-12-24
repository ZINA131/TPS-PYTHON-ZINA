frequences = [72, 75, 80, 78, 85, 90, 76, 82]
print(frequences)
frequences.append(79)
croissant = sorted(frequences)
print(croissant)
decroissant = sorted(frequences, reverse=True)
print(decroissant)
print(frequences.count(80))
print(90 in frequences)
sup_80 = []
for f in frequences:
    if f > 80:
        sup_80.append(f)
print(sup_80)
print(sum(frequences) / len(frequences))