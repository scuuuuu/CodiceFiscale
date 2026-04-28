import numpy as np
import pandas as pd

nome = input("Inserisci il tuo nome: ")
cognome = input("Inserisci il tuo cognome: ")
nascita = input("Inserisci la tua data di nascita GG/MM/YYYY: ")
sex = input("Inserisci il tuo sex (M/F): ")
luogoNascita = input("Inserisci il tuo luogo nascita: ")


def consonanti(testo):
    risultato = ""
    for c in testo.upper():
        if c.isalpha() and c != "A" and c != "E" and c != "I" and c != "O" and c != "U":
            risultato = risultato + c
    return risultato


def vocali(testo):
    risultato = ""
    for c in testo.upper():
        if c == "A" or c == "E" or c == "I" or c == "O" or c == "U":
            risultato = risultato + c
    return risultato


def codice_cognome(cognome):
    cons = consonanti(cognome)
    voc = vocali(cognome)
    risultato = cons + voc + "XXX"
    return risultato[0:3]


def codice_nome(nome):
    cons = consonanti(nome)

    if len(cons) >= 4:
        return cons[0] + cons[2] + cons[3]
    else:
        voc = vocali(nome)
        risultato = cons + voc + "XXX"
        return risultato[0:3]


def codice_data_sesso(nascita, sex):
    giorno, mese, anno = nascita.split("/")

    anno = anno[2:4]

    mesi = {
        "01": "A", "02": "B", "03": "C", "04": "D",
        "05": "E", "06": "H", "07": "L", "08": "M",
        "09": "P", "10": "R", "11": "S", "12": "T"
    }

    mese = mesi[mese]

    giorno = int(giorno)

    if sex.upper() == "F":
        giorno = giorno + 40

    if giorno < 10:
        giorno = "0" + str(giorno)
    else:
        giorno = str(giorno)

    return anno + mese + giorno

def CalcolaCarattereControllo(cf15):
    # Tabelle ufficiali Agenzia delle Entrate
    parita_pari = {
        '0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9,
        'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'F': 5, 'G': 6, 'H': 7, 'I': 8, 'J': 9,
        'K': 10, 'L': 11, 'M': 12, 'N': 13, 'O': 14, 'P': 15, 'Q': 16, 'R': 17, 'S': 18,
        'T': 19, 'U': 20, 'V': 21, 'W': 22, 'X': 23, 'Y': 24, 'Z': 25
    }

    parita_dispari = {
        '0': 1, '1': 0, '2': 5, '3': 7, '4': 9, '5': 13, '6': 15, '7': 17, '8': 19, '9': 21,
        'A': 1, 'B': 0, 'C': 5, 'D': 7, 'E': 9, 'F': 13, 'G': 15, 'H': 17, 'I': 19, 'J': 21,
        'K': 2, 'L': 4, 'M': 18, 'N': 20, 'O': 11, 'P': 3, 'Q': 6, 'R': 8, 'S': 12, 'T': 14,
        'U': 16, 'V': 10, 'W': 22, 'X': 25, 'Y': 24, 'Z': 23
    }

    resto_mappa = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    somma = 0
    for i, char in enumerate(cf15, start=1):
        if i % 2 == 0:  # Posizione Pari (2, 4, 6...)
            somma += parita_pari[char.upper()]
        else:  # Posizione Dispari (1, 3, 5...)
            somma += parita_dispari[char.upper()]

    return resto_mappa[somma % 26]

def TrovaCodiceComune(nomeComune):
    data = pd.read_csv('Elenco-comuni-italiani.csv', sep=';', encoding="latin1")
    rigaComune = ""
    try:
        rigaComune = data[data['Denominazione (Italiana e straniera)'] == nomeComune ]
    except:
        print("Comune "+ nomeComune + " non trovato")
    return rigaComune["Codice Catastale del comune"].item()

cf15 = codice_cognome(cognome)+codice_nome(nome)+codice_data_sesso(nascita, sex)+TrovaCodiceComune(luogoNascita)
cf = cf15 + CalcolaCarattereControllo(cf15)
print("Codice fiscale:", cf)