""" import sqlite3

bd=sqlite3.connect('bdd_stage.sqlite3',check_same_thread=False)

#insertion dans la base des donnees
def inserer_reserve(nom,email,numero,dateres):
    #definir la requete sql
    req='INSERT INTO t_reservation VALUES(?,?,?,?)'
    #creer le curseur .le curseur permet d'excuter la requete sql
    curseur=bd.cursor()
    #fournir les donnes a inserer sous forme d'un tuple
    donnees=(nom,email,numero,dateres)
    #excusssion de la requette sql par le curseur
    curseur.execute(req,donnees)
    #enregistrer de maniere permanente dans la table
    bd.commit() """
import sqlite3
import os

# Créer une fonction qui retourne une nouvelle connexion
def get_db_connection():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(BASE_DIR, 'bdd_stage.sqlite3')
    return sqlite3.connect(db_path)

# Insertion des données
def inserer_reserve(nom, email, numero, dateres):
    conn = get_db_connection()
    cursor = conn.cursor()
    req = 'INSERT INTO treservation (nom, email, numero, dateres) VALUES (?, ?, ?, ?)'
    donnees = (nom, email, numero, dateres)
    cursor.execute(req, donnees)
    conn.commit()
    conn.close()