import json
import crards

# Classe de gesstion des données


def cardsCreator(donnees):
    liste_cartes = []
    conn = sqlite3.connect('card.db')
    cur = conn.cursor()
    matiere = cur.execute("""SELECT matiere FROM Cards;""")
    question = cur.execute("""SELECT question FROM Cards;""")
    reponse = cur.execute("""SELECT reponse FROM Cards;""")
    
    conn.commit()
    conn.close()
    
    for i in donnees:
        nouvelle_carte = crards.card(i, i["question"], i["reponse"])
        liste_cartes.append(nouvelle_carte)
    return liste_cartes

"""============================================================================================"""

import sqlite3

def Is_Initialise():
    conn = sqlite3.connect('card.db')
    cur = conn.cursor()

    result = bool(cur.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='Cards'")
                  .fetchone()
    )

    conn.close()
    return result


def initialise_table_card():
    conn = sqlite3.connect('card.db')
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS Cards;")
    cur.execute("""CREATE TABLE Cards (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        Matiere TEXT,
        Question TEXT,
        Reponse TEXT);
    """)
    conn.commit()
    conn.close()

def add_table_card(Matiere, Question, Reponse):
    conn = sqlite3.connect('card.db')
    cur = conn.cursor()
    
    cur.execute("INSERT INTO Cards (Matiere, Question, Reponse) VALUES (?, ?, ?)", (Matiere, Question, Reponse))
    
    conn.commit()
    conn.close()

def ShowAllCards():
    conn = sqlite3.connect('card.db')
    cur = conn.cursor()
    cur.execute("""SELECT * FROM Cards""")

    res = cur.fetchall()

    return "".join(str(_) + "\n" for _ in res)

def Get_All_Matiere():
    conn = sqlite3.connect('card.db')
    cur = conn.cursor()

    cur.execute("""SELECT Matiere FROM Cards""")
    res = cur.fetchall()

    return "".join(str(_) + "\n" for _ in res)

def Get_All_Quesstion():
    conn = sqlite3.connect('card.db')
    cur = conn.cursor()

    cur.execute("""SELECT Question FROM Cards""")
    res = cur.fetchall()
    
    return "".join(str(_) + "\n" for _ in res)

def Get_All_Reponse():
    conn = sqlite3.connect('card.db')
    cur = conn.cursor()

    cur.execute("""SELECT Reponse FROM Cards""")
    res = cur.fetchall()
    
    return "".join(str(_) + "\n" for _ in res)

def Get_All_Id():
    conn = sqlite3.connect('card.db')
    cur = conn.cursor()

    cur.execute("""SELECT id FROM Cards""")
    res = cur.fetchall()
    
    return "".join(str(_) + "\n" for _ in res) 

def Get_Matiere(id):
    conn = sqlite3.connect('card.db')
    cur = conn.cursor()

    cur.execute("""SELECT Matiere FROM Cards""")
    res = cur.fetchall()

    return "".join(str(_) + "\n" for _ in res)
