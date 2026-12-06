# Exercice 1.5 · Année bissextile
# Maîtriser Python · Chapitre 1 : Variables, types et conditions
# Statut : réussi (tous les tests automatiques passent)
# Écrit et vérifié sur Pythonnn : https://pythonnn-eight.vercel.app/#defi-s1-c5

annee = int(input("Année : "))
if (annee%4==0 and annee % 100!=0)or (annee%400==0):
    print(f"{annee} est bissextile")
else:
    print(f"{annee} n'est pas bissextile")
