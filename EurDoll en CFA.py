"""
euro = 655.96
dollars = 596.04
choix = input("Veuillez faire un choix : \n 1 - CFA en EURO \n 2 - CFA en DOLLARS : ")

while not choix.isdigit() or choix not in ("1", "2"):
    print("Veuillez choisir un nombre entre 1 et 2")
    choix = input(
        "Veuillez faire un choix : \t \n 1 - pour le CFA en EURO \t \n 2 - pour CFA en DOLLARS : "
    )

if choix == "1":
    print("Choix  1 : CFA en EURO :")
    montant = float(input("Veuillez entrer un montant : ? "))
    print(f"(montant) en Euro font : {montant/euro}")
elif choix == "2":
    print("Choix  2 : CFA en DOLLARS :")
    montant = float(input("Veuillez entrer un montant : ? "))
    print(f"{montant} en Euro font : {montant/dollars}")
"""

import py

print(py)
