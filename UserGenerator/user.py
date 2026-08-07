"""
Menu = """Choisissez une option : 

1: Ajouter un élément a la liste 

2: Retirer un élément a la liste

3: Afficher la liste

4: Vider la liste

5: Quitter"""


choice_list = ["1", "2", "3", "4", "5"]

liste_des_courses = []
while True:
    print(Menu)
    user_choice = input("\nFaites un choix \n")

    while user_choice not in choice_list:

        print("Merci de faire un choix entre 1 et 5")

        user_choice = input("\nFaites un choix \n")

    if user_choice == "1":

        item = input("Entrer l'element a ajouter ")

        liste_des_courses.append(item)

    elif user_choice == "2":
        item_to_remove = input("donner le nom de l'element a enlever ")

        while item_to_remove not in liste_des_courses:
            print("L'element démandé n'existe pas dans la liste des courses")
            item_to_remove = input("donner le nom de l'element a enlever ")

        liste_des_courses.remove(item_to_remove)
        print(f"l'élément {item_to_remove} a été enlevé de la liste")

    elif user_choice == "3":

        print(f"Voici votre liste de course {liste_des_courses}")

    elif user_choice == "4":

        liste_des_courses.clear()

        print(liste_des_courses)

    elif user_choice == "5":

        print("Aurevoir..")
        break
"""
#Menu : Ajouter une tâche / Marquer comme terminée / Afficher les tâches / Supprimer une tâche / Quitter.
#Piège à éviter : pour "marquer comme terminée", il te faudra soit une liste de dictionnaires 
# ({"tache": "faire les courses", "faite": False}), soit deux listes séparées. Bon exercice pour réutiliser dictionnaires + listes ensemble.



