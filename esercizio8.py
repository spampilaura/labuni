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
print("Questo programma permette di giocare all'impiccato")
with open("impiccato.json", "r") as file:
    parole = json.load(file)
scelta = random.choice(parole).lower() #sceglie una parola random tra la lista di parole che sarà quella che l'utente dovrà indovinare
alfabeto = "a b c d e f g h i j k l m n o p q r s t u v w y x z"
print(alfabeto)
indovina = "_"* len(scelta) #permette di scrivere la parola con _
print(f"La parola da indovinare è: {indovina}")
tentativi = 3 
print("Hai 3 tentativi")
while tentativi > 0 and indovina != scelta:  
    a = input("Inserisci la lettera o la parola che vuoi provare: ").lower()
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
    print("Mi dispiace, hai perso")