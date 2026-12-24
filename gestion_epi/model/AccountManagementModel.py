import pymysql


def ListeAccounts():
    connexion = pymysql.connect(host="localhost", user="epi",
                                password="epi_mdp", database="epi")
    curseur = connexion.cursor()
    curseur.execute("SELECT id, first_name, last_name, login, role FROM user")
    comptes = curseur.fetchall()
    connexion.close()
    return comptes

def DeleteAccount(id_compte):
    connexion = pymysql.connect(host="localhost", user="epi",
                                password="epi_mdp", database="epi")
    curseur = connexion.cursor()
    curseur.execute(
        "DELETE FROM user WHERE id = %s AND role <> 'Administrateur'",
        (id_compte,),
    )
    supprime = curseur.rowcount == 1
    connexion.commit()
    connexion.close()
    return supprime