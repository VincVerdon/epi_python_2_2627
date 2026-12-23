import pymysql

def CreationAccount(prenom, nom, login, mot_de_passe):

    connexion = pymysql.connect(host="localhost", user="epi",
                                password="epi_mdp", database="epi")
    curseur = connexion.cursor()

    curseur.execute("SELECT id FROM user WHERE login = %s", (login,))
    if curseur.fetchone() is not None:
        connexion.close()
        return False

    curseur.execute(
        "INSERT INTO user (first_name, last_name, login, password, role) "
        "VALUES (%s, %s, %s, %s, 'Utilisateur')",
        (prenom, nom, login, mot_de_passe),
    )
    connexion.commit()
    connexion.close()
    return True