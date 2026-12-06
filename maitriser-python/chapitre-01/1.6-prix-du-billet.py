# Exercice 1.6 · Prix du billet
# Maîtriser Python · Chapitre 1 : Variables, types et conditions
# Statut : réussi (tous les tests automatiques passent)
# Écrit et vérifié sur Pythonnn : https://pythonnn-eight.vercel.app/#defi-s1-c6

age = int(input("Âge : "))
etudiant = input("Étudiant ? (oui/non) ")
reduction = 0
if age < 12:
    reduction = max(reduction, 0.5)
if age >= 65:
    reduction = max(reduction, 0.3)
if etudiant.strip().lower() == "oui":
    reduction = max(reduction, 0.2)
prix = 10 * (1 - reduction)
print(f"Prix : {prix:.2f} €")
