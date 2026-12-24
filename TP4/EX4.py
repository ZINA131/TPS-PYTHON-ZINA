texte = input()
motif = input()
trouve = False
for i in range(len(texte) - len(motif) + 1):
    ok = True
    for j in range(len(motif)):
        if texte[i + j] != motif[j]:
            ok = False
            break
    if ok:
        print("Trouve a l'indice", i)
        trouve = True
if not trouve:
    print("Non trouve")