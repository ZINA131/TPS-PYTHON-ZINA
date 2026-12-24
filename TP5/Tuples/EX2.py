resultat = ("ECG001", "Patient A", 78, "Normal")
identifiant, nom_patient, frequence, etat = resultat
print(identifiant)
print(nom_patient)
print(frequence)
print(etat)
a = 10
b = 20
a, b = b, a
print(a, b)
nouveau_tuple = (identifiant, frequence, etat)
print(nouveau_tuple)
tuple_complet = nouveau_tuple + ("2026-12-18",)
print(tuple_complet)