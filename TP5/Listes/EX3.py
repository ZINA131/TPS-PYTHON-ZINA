equip = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"]
print(equip)
equip.append("Défibrillateur")
equip.remove("Scanner")
print("ECG" in equip)
for e in equip:
    if len(e) > 8:
        print(e)
print(len(equip))
equip_copie = equip.copy()
print(equip)
print(equip_copie)