"""
for i in range(4):
username = input("entrer l'username")
password = input("Entrer le passe")
if username != "admin" and password != 123:
    print("Erreur sur le mot de passe ou le nom d'utilisateur")
else:
    print("Vous etes connecté")
    break

===============================================================================================================


for i in range(3):
    username = input("entrer l'username")
    password = input("Entrer le passe")
    if username == "admin" and password == "123":
        print("Vous etes connecté")
        break
    else:
        print("Erreur sur le mot de passe ou le nom d'utilisateur")


essai_max = 0
while essai_max < 2:
    username = input("entrer l'username")
    password = input("Entrer le passe")
    if username != "admin" or password != "123":
        print("Erreur sur le mot de passe ou le nom d'utilisateur")
        essai_max += 1
    else:
        print("Vous etes connecté")
        break



def m_p():
    essai_max = 0
    while essai_max < 2:
        username = input("entrer l'username")
        password = input("Entrer le passe")
        if username == "admin" and password == "123":
            print("Vous etes connecté")
            break
        else:
            print("Erreur sur le mot de passe ou le nom d'utilisateur")


m_p()

for i in range(2, 12, 2):
    print(i)


ps = input("Entrer le mot de passe : ?")
while ps != "mali2024":
    print("Mot de passe incorrect")
    ps = input("Entrer le mot de passe : ?")

print("Accès autorisé")




machines = ["PC-01", "PC-02", "PC-03", "SERVEUR-01", "PC-04"]
i_num = 1
for i in machines:
    print(f"{i_num} - {i}")
    i_num += 1

somme = 0
for i in range(5):
    n = input("saisi un nombre ")
    n = int(n)
    somme += n
print(somme)
print(somme / 5)



compt = 0
while True:
    nb = input("entrer un nombre : ? \n")
    nb = int(nb)
    if nb == 0:
        break
    else:
        compt += 1
print(compt)



for i in ma_list:
    print(i)

for i in mes_nombres:
    print(i)

for lettre in ma_list:
    print(lettre)


for i, list in enumerate(machines, 1):
    print(f"{i} - {list}")



ma_list = ["Liste 1", "Liste 2", "Liste 3"]
mes_nombres = [-10, -1, 3, -5, -5, 1, 2, 8, 5, 14, 6, 7, 5]
machines = ["PC-01", "PC-02", "PC-03", "SERVEUR-01", "PC-04"]


import random

r = random.randrange(0, 10, 2)
r_1 = r % 2

print(r)
print(r_1)


ma_list = {"Liste": "1", "Liste": "2", "Liste": "3"}

limit = 100
progression = 0
for i in range(limit):
    if progression < limit:
        progression += 3
        print(f"Je suis a {progression} % ")

print(users.get("moussa", "Moussa n'existe pas"))

print(users.get("samake", {}).get("pc", "inconnu"))
users["samake"]["nom"] = "Paul"
print(users["samake"]["nom"])
print(users.get("samake", {}).get("nom", "nom introuvable"))


for i, ls in enumerate(users, 1):
    print(f"- {i} {ls}")





users = {
    "samake": {"nom": "SAMAKE", "pc": "Lenovo", "date": "04/06/2026"},
    "konate": {
        "nom": "KONATE",
        "pc": "Lenovo",
        "date": "04/06/2026",
        "sexe": "feminin",
    },
    "bainy": {"nom": "Bainy", "pc": "Lenovo", "date": "04/06/2026"},
}
if "bainy" in users:
    del users["bainy"]


if "sexe" in users["konate"]:
    del users["konate"]["sexe"]

else:
    print("Je le vois pas")


if "date" in users["samake"]:
    del users["samake"]["date"]


for i in users:
    if "diabate" in users:
        print("Diabaté existe deja")
    else:
        users["samake"]["nom"] = "diabateba"

users["mandiaba"] = {"nom": "mr_d", "age": 37}

del users["konate"]["date"]


d = {"spam": "ham", "knights": "lumberjack", "bacon": "sausage"}


for i, key in enumerate(d, 1):
    print(f"{i}  - {d[key]}")
from collections import defaultdict



import random
from pprint import pprint

print(dir(random))





ch = r"C:/Users/Mr. D !/Desktop"
coller = os.path.join(ch, "MonSIra")

if os.path.exists(coller):
    print("Il existe deja")
else:
    os.makedirs(coller)




    coller = os.path.join(r"C:/Users/Mr. D !/Desktop", "MonSIra")

if os.path.exists(coller):
    print("Il existe deja")
else:
    os.makedirs(coller)



with open(chemin, "w") as fichier:
    ecrire = fichier.write("\nJe viens d'ajouter ce texte ")
print(ecrire)
"""

import os
import random
