import json
import crards
import os

# Classe de gesstion des données


def est_pret():
    if not os.path.exists('card.db'):
        return False
    
    with sqlite3.connect('card.db') as conn:
        cur = conn.cursor()
        res = cur.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='Cards'").fetchone()
        return bool(res)


def cardsCreator(donnees):
    liste_cartes = []
    with sqlite3.connect('card.db') as conn:
        cur = conn.cursor()
        matiere = cur.execute("""SELECT matiere FROM Cards;""")
        question = cur.execute("""SELECT question FROM Cards;""")
        reponse = cur.execute("""SELECT reponse FROM Cards;""")
    
        conn.commit()
    
    for i in donnees:
        nouvelle_carte = crards.card(i, i["question"], i["reponse"])
        liste_cartes.append(nouvelle_carte)
    
    return liste_cartes

"""============================================================================================"""

import sqlite3

def Is_Initialise():
    with sqlite3.connect('card.db') as conn:
        cur = conn.cursor()

        result = bool(cur.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='Cards'")
                      .fetchone()
        )
    
    return result


def initialise_table_card():
    with sqlite3.connect('card.db') as conn:
        cur = conn.cursor()
        cur.execute("DROP TABLE IF EXISTS Cards;")
        cur.execute("""CREATE TABLE Cards (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Matiere TEXT,
            Question TEXT,
            Reponse TEXT);
        """)
        conn.commit()

def add_table_card(Matiere: str, Question: str, Reponse: str):
    with sqlite3.connect('card.db') as conn:
        cur = conn.cursor()

        cur.execute("INSERT INTO Cards (Matiere, Question, Reponse) VALUES (?, ?, ?)", (Matiere, Question, Reponse))

        conn.commit()

def ShowAllCards():
    with sqlite3.connect('card.db') as conn:
        cur = conn.cursor()
        cur.execute("""SELECT * FROM Cards""")

        res = cur.fetchall()

    return "".join(str(_) + "\n" for _ in res)

def Get_All_Matiere():
    with sqlite3.connect('card.db') as conn:
        cur = conn.cursor()

        cur.execute("""SELECT Matiere FROM Cards""")
        res = cur.fetchall()

    return "".join(str(_) + "\n" for _ in res)

def Get_All_Quesstion():
    with sqlite3.connect('card.db') as conn:
        cur = conn.cursor()

        cur.execute("""SELECT Question FROM Cards""")
        res = cur.fetchall()
    
    return "".join(str(_) + "\n" for _ in res)

def Get_All_Reponse():
    with sqlite3.connect('card.db') as conn:
        cur = conn.cursor()

        cur.execute("""SELECT Reponse FROM Cards""")
        res = cur.fetchall()
    
    return "".join(str(_) + "\n" for _ in res)

def Get_All_Id():
    with sqlite3.connect('card.db') as conn:
        cur = conn.cursor()

        cur.execute("""SELECT id FROM Cards""")
        res = cur.fetchall()
    
    return "".join(str(_) + "\n" for _ in res) 

def Get_Matiere(id: int):
    conn = sqlite3.connect('card.db')
    cur = conn.cursor()

    cur.execute("""SELECT Matiere FROM Cards WHERE ?""", id)
    res = cur.fetchall()

    return "".join(str(_) + "\n" for _ in res)
