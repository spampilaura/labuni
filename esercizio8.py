#
# File: Esercizio8.py
#
# Author: L.Rossi
#
# Date: 2026/05/19
#
# Version: 1.0
#
# Description: Gioco dell'impiccato
#
import json 
import random 
import os
def gioco(scelta): 
    alfabeto = "a b c d e f g h i j k l m n o p q r s t u v w x y z"
    print(alfabeto)
    indovina = "_"* len(scelta) #permette di scrivere la parola con _
    print(f"La parola da indovinare è: {indovina}, lunga: {len(scelta)} lettere")
    tentativi = 3 
    print("Hai 3 tentativi")
    while tentativi > 0 and indovina != scelta:  
        a = input("Inserisci la lettera o la parola che vuoi provare: ").lower().strip()
        if a == scelta: 
            indovina = scelta
            break
        if a not in scelta:
            tentativi = tentativi -1 # ogni volta che dice una lettera che non c'è togli un tentativo fino, si ha fino a 3 tentativi sbagliati
            print(f"Hai sbagliato, hai ancora: {tentativi}")
            print(indovina)
        else: 
            print(f"La lettera {a} è presente")
            for i in range(len(scelta)): # scorre tutte le posizioni della parola da indovinare 
                if scelta[i] == a: # controlla se la lettera in input corrisponde alla lettera presente nella parola da indovinare in quella posizione
                    indovina = indovina[:i] + a + indovina[i+1:] # sostituisce _ con la lettera indovinata; i : permettono di dividere la stringa per posizione la lettera nella posizione corretta 
            print(indovina)
        alfabeto = alfabeto.replace(a, "⨯") # sostituisce la lettera scritta in input con ⨯ cosi che sia "eliminata" e non venga più presa in considerazione tra le lettere in opzione
        print(alfabeto)
    if indovina == scelta: 
        print("Hai vinto!!!")
    else: 
        print(f"Mi dispiace, hai perso. La parola era: {scelta}")

def LBYL(): # controlla prima che l'operazione sia possibile, solo se il controllo è positivo esegue
    if os.path.exists("impiccato.json"): # controlla se il file esiste prima di provare ad aprirlo
        with open("impiccato.json", "r") as file:
            parole = json.load(file)
        if len(parole) > 0:
            scelta = random.choice(parole).lower()
            gioco(scelta)
        else:
            print("La lista è vuota")
    else:
        print("Il file non esiste")

def EAFP():  # prova a eseguire l'operazione e gestisce eventuali errori tramite except
    try:
        with open("impiccato.json", "r") as file:
            parole = json.load(file)

        scelta = random.choice(parole).lower()

    except FileNotFoundError:
        print("Il file non esiste")

    except json.JSONDecodeError:
        print("Il file JSON non è valido")

    except IndexError:
        print("La lista è vuota")

    else:
        gioco(scelta)

print("Questo programma permette di giocare all'impiccato")
print("Si scelga la modalità 1: LBYL oppure la modalità 2: EAFP")
modalità = input("Quale modalità vuoi utilizzare: ")
while True: 
    if modalità == "1": 
        LBYL()
    elif modalità == "2":
        EAFP()
    else: 
        modalità = input("Hai inserito una scelta non proposta. Riprova: ")
        continue
    break   