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




    print(f"{i_num} -  : {d_diabate["DIABATE"]}")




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




che = r"C:/Users/Mr. D !/Desktop/mon_json.json"




with open(che, "r") as f:




    a = json.load(f)
print(a)






che = r"C:/Users/Mr. D !/Desktop/mon_json.json"

print(os.path.dirname(che))




print(os.path.splitext(che)[1])







che = Path(r"C:/Users/Mr. D !/Desktop/mon_json.json")

print(che.parent)




print(che.suffix)




print(Path.home())




print(Path.cwd())





p = Path.home()




tel = p / "Téléchargements"
print(tel)




tel_2 = p.joinpath(r"Desktop", "mon_json.json")




print(tel_2)




print(tel_2.parent)




print(tel_2.suffix)




with open(tel_2, "r") as f:

    print(f.read())




print(tel_2.name)




print(tel_2.suffixes)




print(tel_2.parts)




print(tel_2.exists())




print(tel_2.is_file())




print(tel_2.is_dir())


print(p.is_dir())








from pathlib import Path





p = Path.home()
print(p)




bureau = p / "Desktop" / "mon_python" / "python_2" / "python_3"




bureau_2 = p / "Desktop" / "son_truc.txt"




p_2 = Path(bureau / "new_file.json")




print(p_2)




with open(p_2, "w") as f:




    json.dump("ceci est un json", f)







p = Path.home()
print(p)




bureau = p / "Desktop" / "mon_python" / "python_2" / "python_3"




os.makedirs(bureau, exist_ok=True)




fichier = bureau / "new_json.json"
print(fichier)

fichier.touch()






p = Path.home()




bureau = p / "Desktop" / "okok"




bureau.mkdir(parents=True, exist_ok=True)




fichier = bureau / "new_json.json"

fichier.touch()





with open(fichier, "w") as f:




    inside = json.dump("voici un fichier json non vide", f)
print(inside)





with open(fichier, "r") as f:




    inside = json.load(f)
print(inside)







p_parent = Path.home()



chemin_texte = p_parent / "Desktop" / "dosser_de_fichier_texte"



chemin_texte.mkdir(parents=True, exist_ok=True)



fichier_texte = chemin_texte / "mon_texte.txt"



fichier_texte.touch()



chemin_json = p_parent / "Desktop" / "dossier_de_fichier_json"



chemin_json.mkdir(parents=True, exist_ok=True)



fichier_json = chemin_json / "fichier_json.json"



fichier_json.touch()



d_diabate = {


    "DIABATE": {


        "nom_et_prenom": "Boubacar DIABATE",


        "age": 37,


        "profession": "IT Man",


        "statut": "marié",


        "enfant": 4,


    },


    "DIARRA": {


        "nom_et_prenom": "Moumouni DIARRA",


        "age": 38,


        "profession": "Logistique et transport",


        "statut": "marié",


        "enfant": 1,


    },


}




with open(fichier_texte, "w") as f:



    ecrire_dans_texte = f.write("Je suis un fichier .txt")



    # print(ecrire_dans_texte)




with open(fichier_json, "w") as f:



    ecrire_dans_json = json.dump(d_diabate, f, indent=4)



    # print(ecrire_dans_json)




with open(fichier_json, "r") as f:


    mon_json = json.load(f)


    print(mon_json)




with open(fichier_texte, "r") as f:



    lire_dans_texte = f.read()



    # print(lire_dans_texte)


for i, cle in enumerate(mon_json["DIABATE"], 1):



    print(f"{i} - {cle} : ", mon_json["DIABATE"][cle])




for i, cle in enumerate(mon_json["DIARRA"], 1):



    print(f"{i} - {cle} : ", mon_json["DIARRA"][cle])


mon_json["DIARRA"]["pays"] = "mali"


print(mon_json)


# fichier_texte.unlink()


# supprimer_texte = chemin_texte.rmdir()


print(chemin_texte)
import shutil



shutil.rmtree(chemin_texte)










d_diabate = {


    "DIABATE": {


        "nom_et_prenom": "Boubacar DIABATE",


        "age": 37,


        "profession": "IT Man",


        "statut": "marié",


        "enfant": 4,


    },


    "DIARRA": {


        "nom_et_prenom": "Moumouni DIARRA",


        "age": 38,


        "profession": "Logistique et transport",


        "statut": "marié",


        "enfant": 1,


    },


}


import os
import random


import json


from pathlib import Path




from pathlib import Path



p_direct = Path.home() / "Desktop" / "dossier_direct"


p_direct.mkdir(parents=True, exist_ok=True)


fichier_txt = p_direct / "fichier_direct.txt"


fichier_txt.touch(), fichier_txt.write_text("Hello World")


print(fichier_txt.read_text())




p_direct = Path.home() / "Desktop" / "dossier_direct"


p_direct.mkdir(parents=True, exist_ok=True)


p_json = p_direct / "json_direct.json"


p_json.touch(exist_ok=True)


with open(p_json, "w") as f:


    json.dump(


        d_diabate,
        f,
    )


with open(p_json, "r") as f:


    j_o = json.load(f)



for i, cle in enumerate(j_o, 1):
    print(i, cle)


for i, cle in enumerate(j_o["DIARRA"]):


    print(f"{i} - {cle} : {j_o["DIARRA"][cle]}")




with open(fichier_txt, "a") as f:


    a_texte = f.write("\nanother line")


print(fichier_txt.read_text())



n_desk = Path.home() / "Desktop"


for f in n_desk.iterdir():
    print(f.name)








for f in Path.cwd().iterdir():
    print(f.name)


mon_di = Path(r"C:\\Python")
print(mon_di.iterdir())
for f in mon_di.iterdir():
    print(f.name)


print(Path.cwd())


fd = mon_di / "fd"


fd.mkdir(exist_ok=True)
import shutil

fd.rmdir()






p_direct = Path.home() / r"Desktop"


p_direct.mkdir(parents=True, exist_ok=True)


fichier_txt = p_direct / r"fichier_direct.txt"


fichier_txt.touch(), fichier_txt.write_text("Hello World")



p_json = p_direct / r"json_direct.json"


p_json.touch(exist_ok=True)


nb_pdf = 0


nb_txt = 0


nb_xml = 0

import shutil



so = Path.home() / "Desktop"
for f in so.iterdir():


    if f.suffix == ".png":
        print(f.name)


mon_im = so / "bypass win11.png"


print(mon_im.suffix)


nouveau_nom = mon_im.stem + "-lowres" + mon_im.suffix


print(nouveau_nom)  # bypass win11-lowres.png





extensions_vers_dossier = {


    # Images


    ".jpg": "Images",


    ".jpeg": "Images",


    ".png": "Images",


    ".gif": "Images",


    ".svg": "Images",


    # Documents


    ".pdf": "Documents",


    ".docx": "Documents",


    ".txt": "Documents",


    ".xlsx": "Documents",


    ".pptx": "Documents",


    # Vidéos


    ".mp4": "Videos",


    ".avi": "Videos",


    ".mkv": "Videos",


    # Audio


    ".mp3": "Audio",


    ".wav": "Audio",


    # Archives


    ".zip": "Archives",


    ".rar": "Archives",


    ".7z": "Archives",


    # Code / Data


    ".py": "Code",


    ".json": "Code",


    ".csv": "Code",


}


from pathlib import Path



so = Path.home() / "Desktop"

for f in so.iterdir():


    if f.is_file() and f.suffix in extensions_vers_dossier:


        nom_dossier = extensions_vers_dossier[f.suffix]


        print(f"{f.name} → irait dans le dossier '{nom_dossier}'")








stock = {


    "pommes": 12,


    "bananes": 5,


    "oranges": 20,


}


print(f"il reste {stock['bananes']} bananes en stock")




for fruit in stock:


    print(f"{fruit} : {stock[fruit]}")




prix = {


    "pommes": 500,


    "bananes": 300,


    "oranges": 400,


}


for f in stock:


    if f in prix and prix[f] < 400:


        print(f"{f} est en promo a 300 FCFA")




exo = Path(Path.home() / r"Desktop/exercice_fruits")


exo.mkdir(parents=True, exist_ok=True)


stocker_json = exo / "stock.json"


stocker_json.touch(exist_ok=True)


with open(stocker_json, "w") as f:


    je_stock = json.dump(stock, f)


with open(stocker_json, "r") as f:


    je_lis = json.load(f)


for f in je_lis:


    if je_lis[f] < 10:


        print(f"{f} est inferieur a 10")




categories = {


    ".txt": "Textes",


    ".json": "Données",


    ".py": "Scripts",


}


for f in exo.iterdir():


    if f.is_file() and f.suffix in categories:


        print(f"{f.name} appartient a la categories {categories[f.suffix]}")










projet = Path.home() / r"Desktop" / "mini_projet"


projet.mkdir(exist_ok=True, parents=True)


test_txt = projet / "test.txt"


test_txt.touch(exist_ok=True)


test_py = projet / "test.py"


test_py.touch(exist_ok=True)


test_png = projet / "test.png"


test_png.touch(exist_ok=True)


test_pdf = projet / "test.pdf"


test_pdf.touch(exist_ok=True)


test_xyz = projet / "test.xyz"


test_xyz.touch(exist_ok=True)




compteur = {


    "Textes": 0,


    "Scripts": 0,


    "Images": 0,


    "Documents": 0,


    "Non classe": 0,


}


categories = {


    # Images


    ".jpg": "Images",


    ".jpeg": "Images",


    ".png": "Images",


    ".gif": "Images",


    ".svg": "Images",


    # Documents


    ".pdf": "Documents",


    ".docx": "Documents",


    ".txt": "Documents",


    ".xlsx": "Documents",


    ".pptx": "Documents",


    # Vidéos


    ".mp4": "Videos",


    ".avi": "Videos",


    ".mkv": "Videos",


    # Audio


    ".mp3": "Audio",


    ".wav": "Audio",


    # Archives


    ".zip": "Archives",


    ".rar": "Archives",


    ".7z": "Archives",


    # Code / Data


    ".py": "Code",


    ".json": "Code",


    ".csv": "Code",


}




chemin = Path.home() / "Desktop" / "extension"
for f in chemin.iterdir():


    if f.suffix in categories:


        placement = f"{f.name} : {categories[f.suffix]}"
        print(placement)



chemin_des = Path.home() / "Desktop"


mon_text = chemin_des / "mon_texte.txt"


mon_text.write_text("Je suis un chemin de texte")


print(mon_text.read_text())


mon_text.write_text("chemin de texte")


print(mon_text.read_text())


with open(mon_text, "a") as f:


    f.write("\nJe suis un autre chemin")


print(mon_text.read_text())





chemin_des = Path.home() / "Desktop"


list_dossier = [f for f in chemin_des.iterdir() if f.is_file()]


print(type(list_dossier))






logging.basicConfig(


    level=logging.DEBUG,


    filename="app.log",
    filemode="a",


    format="%(asctime)s : %(levelname)s : %(message)s",
)



logging.debug("La fonction a bien été exécutée")


logging.info("Message d'information général")


logging.warning("Attention !")


logging.error("Une erreur est arrivée")


logging.critical("Erreur critique")





import emoji



print(emoji.emojize("Python is :thumbs_up:"))


print(emoji.emojize("Python is :thumbsup:", language="alias"))


print(emoji.demojize("Python is 👍"





from faker.providers import BaseProvider
import random




class MaliProvider(BaseProvider):


    prenoms_hommes = [


        "Amadou",


        "Ibrahim",


        "Moussa",


        "Oumar",


        "Seydou",


        "Mamadou",


        "Boubacar",


        "Modibo",


        "Souleymane",


        "Adama",


        "Aliou",


        "Bakary",


        "Cheick",


        "Drissa",


        "Fousseyni",


        "Yacouba",


        "Youssouf",


        "Sidi",


    ]


    prenoms_femmes = [


        "Aminata",


        "Fatoumata",


        "Kadiatou",


        "Mariam",


        "Awa",


        "Rokia",


        "Assitan",


        "Djeneba",


        "Salimata",


        "Bintou",


        "Nana",


        "Oumou",


        "Kadidia",


        "Sira",


        "Hawa",


        "Djénébou",


        "Korotoumou",


    ]


    noms_famille = [


        "Traoré",


        "Diarra",


        "Keïta",


        "Coulibaly",


        "Sidibé",


        "Diallo",


        "Cissé",


        "Touré",


        "Konaté",


        "Sanogo",


        "Kouyaté",


        "Doumbia",


        "Camara",


        "Diakité",


        "Sacko",


        "Sangaré",


        "Tounkara",


        "Berthé",


        "Dembélé",


        "Fofana",


        "Maïga",


        "Cissoko",


        "Kanté",


    ]

    def nom_homme(self):


        return f"{self.random_element(self.prenoms_hommes)} {self.random_element(self.noms_famille)}"

    def nom_femme(self):


        return f"{self.random_element(self.prenoms_femmes)} {self.random_element(self.noms_famille)}"

    def nom_mali(self):


        return random.choice([self.nom_homme(), self.nom_femme()])




fake = Faker()


fake.add_provider(MaliProvider)



print(fake.nom_mali())




langue = {"francais": "fr_FR", "English": "en_US", "canada": "fr_CA"}

mon_fake = Faker(locale=langue["francais"])

print(mon_fake.unique.name())



import os
import random


import json



from pathlib import Path
import shutil



import sys


import logging
from pprint import pprint


# import antigravity


import requests

from faker import Faker


user = {"Moussa": {"Moussa": "Z"}, "Balde": {"balde": "Diarra"}}

print(user.get("Balde", "N/A"))

liste = [4, 1, 5, 8, 9, 7]

liste_des_courses = []
"""

# Menu : Ajouter une tâche / Marquer comme terminée / Afficher les tâches / Supprimer une tâche / Quitter.

# Piège à éviter : pour "marquer comme terminée", il te faudra soit une liste de dictionnaires

# ({"tache": "faire les courses", "faite": False}), soit deux listes séparées. Bon exercice pour réutiliser dictionnaires + listes ensemble.


options_menu = """
This is the choices avalable :


1 : Add a task

2 : Mark as completed

3 : View tasks

4 : Delete a task

5 : Exit the program """

choice_task = ["1", "2", "3", "4", "5"]

liste_todo = []

while True:
    print(options_menu)

    task = input("\nchoose a option in the menu : ? \n")

    while task not in choice_task:

        task = input(
            "\nyour choice d'ont exist in the menu, please make a choice : ? \n"
        )

    if task == "1":

        add = input("\nYou have chosen option 1 : add a task : \n")
        while add in liste_todo:
            add = input(
                f"\n this task already exist in your list : check it 👉 {liste_todo}\n try to add another : ??"
            )
            continue
        liste_todo.append(add)

    elif task == "2":

        print("You have chosen option 2 : task marked like : done !!")

    elif task == "3":

        print(
            f"\nyou have chosen option 3 : this is your to do list 👉 {liste_todo}\n "
        )
    elif task == "4":

        task_select = input(
            f'\nYou have chosen option 4 : You must type "r" for remove a task \n'
        )

        while task_select != "r":

            task_select = input(f'You must type "r" for remove a task \n')

        rm_task = input(
            f"Now what task want you remove ?? , check your todo list 👉 {liste_todo} \n"
        )

        tentative = 0

        while rm_task not in liste_todo:

            while tentative < 3:
                print(
                    f"\nthis task d'ont exist in you list, check it 👉 : {liste_todo} \n"
                )

                rm_task = input("what task want you remove ?? \n")

                tentative += 1
                continue
            print(
                "\nYou have reached the maximum number of attempts; please select an option from the menu list again.\n"
            )
            break
    elif task == "5":
        program_quit = ""
        while program_quit != "q":
            program_quit = input(f'\nYou have chosen to quit the program : type "q" \n')
        else:
            print("\nYou quit the program...")
        break
