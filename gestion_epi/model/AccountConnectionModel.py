import pymysql


def VerificationAccount(login, mot_de_passe):
    connexion = pymysql.connect(host="localhost", user="epi",
                                password="epi_mdp", database="epi")
    curseur = connexion.cursor()
    curseur.execute(
        "SELECT role FROM user WHERE login = %s AND BINARY password = %s",
        (login, mot_de_passe),
    )
    utilisateur = curseur.fetchone()
    connexion.close()
    return utilisateur[0] if utilisateur else None