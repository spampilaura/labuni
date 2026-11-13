#
# File: esercizio7.py
#
# Author: L.Rossi
#
# Date: 2026/06/15
#
# Version: 1.0
#
# Description: Giocare con le tabelline 
#
'''punto 1) generare la tabellina corrispondente al numero inserito come input'''
print("Questo programma permette di giocare con le tabelline")
print("Prima parte: si scelga un numero sul quale si vuole generare la tabellina")
n = input("Inserisci un numero intero positivo: ")

def controllo(n) : # funzione per il controllo del numero inserito così posso utilizzarlo anche nel punto 2)
    ''' punto 3) e 4) controllo dell'inserimento '''
    while not n.isdigit(): # controllo per vedere che non inserisca una lettera, un carattere speciale o un numero decimale
        n = input("Devi inserire un numero. Risposta: ")
    return n 

n = controllo(n) # utilizziamo il controllo, per vedere se l'utente inserisce il numero giusto per generare le tabelline
n = int(n)
print(f"Il numero selezionato è: {n}")

def tabellina(n):
    while True: # cosi che va all'infinito
        yield i*n # yield viene usato per definire i generatori 
''' punto 2) loop che chieda in input di indovinare il valore corrente della tabellina '''
print("Seconda parte: giochiamo insieme!Ti sarà chiesto di scrivere il risultato di una moltiplicazione della tabellina scelta. Se non vorrai più continuare, scrivi 'esci'.")
i = 0
uscita = False
for risultato in tabellina(n): #risultato della tabellina
    while True: 
        risposta = input(f"Quanto fa {i} x {n}?: ")
        if risposta == "esci":
            print("Grazie per aver giocato!")
            uscita = True
            break # senno continuerà all'infinito a visualizzare il controllo perchè esci is not digit
        risposta = controllo(risposta) #controllo della risposta
        risposta = int(risposta)
        if risposta == risultato : 
            print("Giusto!")
            break # senno continuerà all'infinito a chiedere 0xn
        else :
            print("Hai sbagliato. ")
    i = i+1
    if uscita :
        break 