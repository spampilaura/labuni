#
# File: esercizio6.py
#
# Author: L.Rossi
#
# Date: 2026/10/12
#
# Version: 1.0
#
# Description: Approccio delle classi e dei method 
#
import rubrica 

''' punto 1) riscrivere esercizio3.py in formato classe, permettendo di aprire, modificare (aggiungere e rimuovere) e stampare gli elementi '''
rb = rubrica.Rubrica() # crea un oggetto della classe 
rb.APRI("rubrica.json") # richiama il metodo APRI del file rubrica.py e apre il file chimato rubrica.json 
print(rb.nome) # contiene tutti i contatti letti dal file 
rb.AGGIUNGI() # richiama il metodo AGGIUNGI del file rubrica.py
print(rb.nome)
rb.RIMUOVI() # richiama il metodo RIMUOVI del file rubrica.py
print(rb.nome)
rb.SALVA("rubrica.txt")
rb.STAMPA()