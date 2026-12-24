equipements = {"ECG001": "Fonctionnel", "IRM001": "En maintenance", "SCN001": "Fonctionnel", "ECH001": "Hors service"}
print(equipements)
print(equipements["IRM001"])
equipements["DEF001"] = "Fonctionnel"
equipements["ECH001"] = "En maintenance"
del equipements["SCN001"]
c = 0
for eq, etat in equipements.items():
    if etat == "Fonctionnel":
        print(eq)
        c += 1
print(len(equipements))
print(c)