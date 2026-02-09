import mysql.connector;
from datetime import datetime

connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password= "fam@2025",
    database = "pointages"
)
if connection.is_connected():
    print("La connexion à la bas de données est réussie")
def ajout_apprenant(nom, prenom, promo, statut_pointage, date_pointage, heure_pointage):
    cursor=connection.cursor()
    query = """
    insert into apprenant(nom, prenom, promo, statut_pointage, date_pointage, heure_pointage) values (%s, %s, %s, %s,%s, %s)
    """
    cursor.execute(query,(nom, prenom, promo, statut_pointage, date_pointage, heure_pointage))
    connection.commit()
    print(f"L'apprenant {nom} {prenom} de la {promo} ajoutés avec succès.")
def liste_apprenant():
    cursor = connection.cursor()
    query = "select * from apprenant"
    cursor.execute(query)
    rows = cursor.fetchall()
    if not rows:
        print("Aucun apprenant disponible")
    else:
        for row in rows:
            print(f"{row[0]}- {row[1]} {row[2]} {row[4]} {row[3]}")

def modifier_apprenant(statut_pointage, date_pointage, heure_pointage, id_student):
    cursor = connection.cursor()
    query ="Update apprenant set statut_pointage = %s , date_pointage = %s, heure_pointage = %s where id_student = %s"
    cursor.execute(query, (statut_pointage, date_pointage, heure_pointage, id_student))
    connection.commit()
    print(f"L'apprenant avec l'id {id_student} est marqué comme {statut_pointage}")
def supprimer_apprenant(id_student):
    cursor = connection.cursor()
    query = "delete from apprenant where id_student = %s"
    cursor.execute(query,(id_student,))
    connection.commit()
    print(f"L'apprenant avec l'id {id_student} a été supprimer avec succès")
def liste_apprenant_presents():
    dic_present={}
    list_present=[]
    cursor = connection.cursor()
    query = "select * from apprenant"
    cursor.execute(query)
    for row in cursor.fetchall():
        if row[3].lower().startswith("p"):
            dic_present = {
            "nom": row[1],
            "prenom": row[2],
            "promo": row[4],
            "date": row[5],
            "heure": row[6]
            }
            list_present.append(dic_present)
    if list_present:
        for element in list_present:
            print(f"{element["prenom"]} {element["nom"]} {element["promo"]} {element["date"]} {element["heure"]}")
    else:
        print("Aucun apprenant présent")
def rechercher():
    cursor = connection.cursor()
    query = "select * from apprenant"
    cursor.execute(query)
    rows = cursor.fetchall()
    if not rows:
        print("Aucun apprenant disponible")
    else:
        nom = input("Entrer le nom : ")
        prenom = input("Entrer le prenom : ")
        found = False
        for row in rows:
            if row[1].lower()==nom.lower() and row[2].lower()==prenom.lower():
                print("-" * 10)
                print(f"{row[2]} {row[1]} {row[4]}")
                found = True
                break  
        if not found:
            print("-" * 10)
            print("L'apprenant n'existe pas")
def menu():
    print("-")
    print("1. Ajouter un apprenant")
    print("2. Lister les  apprenant")
    print("3. Lister les  apprenant présents")
    print("4. Modifier un apprenant")
    print("5. Supprimer un apprenant")
    print("6. Rechercher un apprenant")
    print("-")
    requette = input("Choisis un numéro : ")
    return requette
while True:
    choix = menu()
    match choix:
        case "1":
            print("L'ajout d'un apprenant")
            print("-" * 10)
            now = datetime.now()
            date = now.date()
            heure = now.time()
            nom = input("Entrer le nom : ")
            prenom = input("Entrer le prénom : ")
            promo = input("Entrer la promo: ")
            statut_pointage = "Absent"
            print("-" * 10)
            ajout_apprenant(nom, prenom, promo, statut_pointage, date, heure)
        case "2":
            print("La liste des apprenants")
            print("-" * 10)
            liste_apprenant()
        case "3":
            print("La liste des apprenants présents")
            print("-" * 10)
            liste_apprenant_presents()
        case "4":
            print("Pointer un apprenant")
            print("-" * 10)
            cursor = connection.cursor()
            query = "select * from apprenant"
            cursor.execute(query)
            rows = cursor.fetchall()
            if not rows:
                print("Aucun apprenant disponible")
            else:
                for row in rows:
                    print(f"{row[0]}- {row[1]} {row[2]} {row[4]} {row[3]} {row[5]} {row[6]}")
                now = datetime.now()
                date_pointage = now.date()
                heure_pointage = now.time()
                id_student = input("Entrer l'id : ")
                statut_pointage = input("Changer le statut : ")
                print("-" * 10)
                modifier_apprenant(statut_pointage, date_pointage, heure_pointage, id_student)
        case "5":
            cursor = connection.cursor()
            query = "select * from apprenant"
            cursor.execute(query)
            rows = cursor.fetchall()
            if not rows:
                print("Aucun apprenant disponible")
            else:
                for row in rows:
                    print(f"{row[0]}- {row[1]} {row[2]} {row[4]} {row[3]} {row[5]} {row[6]}")
                id_student = input("Entrer l'id de l'apprenant: ")
                print("-" * 10)
                supprimer_apprenant(id_student)
        case "6":
            print("L'apprenant recherché")
            print("-" * 10)
            rechercher()
        case _:
            connection.close()
            exit()