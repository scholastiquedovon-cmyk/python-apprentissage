# Exercice 1.4 · Le plus grand
# Maîtriser Python · Chapitre 1 : Variables, types et conditions
# Statut : réussi (tous les tests automatiques passent)
# Écrit et vérifié sur Pythonnn : https://pythonnn-eight.vercel.app/#defi-s1-c4

a = float(input("Nombre 1 : "))
b = float(input("Nombre 2 : "))
c = float(input("Nombre 3 : "))
plus_grand = a
if b > plus_grand:
    plus_grand = b
if c > plus_grand:
    plus_grand = c
print("Le plus grand est ", plus_grand)
