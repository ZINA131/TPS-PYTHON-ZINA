temperatures = [36.8, 37.1, 37.5, 38.2, 37.9, 37.4]
print(temperatures)
print(temperatures[0], temperatures[-1])
print(temperatures[2])
temperatures.append(37.2)
temperatures[1] = 37.0
temperatures.remove(38.2)
print(len(temperatures))
moy = sum(temperatures) / len(temperatures)
print(moy)
print(max(temperatures), min(temperatures))
for t in temperatures:
    if t > 37.5:
        print(t)