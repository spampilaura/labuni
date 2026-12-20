class Rubrica: 
    ''' inizializzazione ''' 
    def __init__(self, nome=None):
        if nome is None: 
            self.nome = {}
        else: 
            self.nome = nome
        self.aperta = False  

    ''' metodo APRI, permette di aprire un file esterno '''
    def APRI(self, nome_file):
        self.aperta = True # per il controllo che venga aperta prima di fare aggiungi  
        if nome_file.endswith('.json'): 
            import json 
            with open(nome_file, "r") as file: # with open con la modalità r per leggere il file 
            # legge il contenuto del file inserito 
                self.nome = json.load(file)
        elif nome_file.endswith(".txt"):
            self.nome = {}
            with open(nome_file, "r") as file: 
                righe = file.readlines()
        else: 
            print("Il formato file non è sopportato")
        print(f"Ho aperto il file {nome_file}")

    ''' metodo AGGIUNGI, permette di aggiungere un elemento alla rubrica'''
    def AGGIUNGI(self): 
        # se non hai aperto il file: 
        if self.aperta == False: 
            print("Prima apri una rubrica")
        # se il file è aperto: 
        else :
            print("Ora dovrai compilare un questonario con gli elementi principali del contatto che vuoi aggiungere alla rubrica.")
            nome = input("Nome: ").strip() # strip per evitare gli spazi 
            giorno = int(input("Giorno di nascita: "))
            mese = input("Mese di nascita: ")
            anno = int(input("Anno di nascita: "))
            età = int(input("Età: "))
            sesso = input("Sesso: ")
            mail = input("Mail: ")

            # permette di aggiungere al file json gli elementi inseriti nei parametri sopra 
            self.nome[nome] = { "giorno": giorno, "mese": mese, "anno": anno, "età": età, "sesso": sesso, "mail": mail}

    ''' metodo RIMUOVI, permette di rimuovere un elemento '''
    def RIMUOVI(self): 
        # bisogna controllare che nella rubrica si sia minimo un elemento 
        if len(self.nome) == 0: 
            print("La rubrica è vuota")
        else: 
            # chiediamo quale contatto si voglia rimuovere
            nome = input("Quale contatto vuoi rimuovere? ").strip()
            if nome in self.nome: 
                del self.nome[nome] # se l'input è all'interno del dizionario allora viene rimosso (con l'elemento: del)
                print(f"Il contatto {nome.upper()} è stato rimosso") # se l'input è all'interno del dizionario allora viene rimosso (con l'elemento: pass)
            else: 
                print(f"il contatto {nome.upper()} non esiste in rubrica")

    ''' metodo SALVA, permette di salvare la rubrica su un file'''
    def SALVA(self, nome_file): 
        if len(self.nome) == 0: 
            print("La rubrica è vuota")
        else: 
            # se il file termina con .json esegui questo
            if nome_file.endswith(".json"): 
                import json # importa json 
                with open(nome_file, "w") as file: # with open con la modalità w per scrivere dentro al file 
                    json.dump(self.nome, file, indent = 4) # salva il dizionario della rubrica nel file JSON, indent = 4 solo per un aspetto visivo migliore
            # se il file termina con .txt esegui questo 
            elif nome_file.endswith(".txt"):  
                with open(nome_file, "w") as file: 
                    # scorre tutti i contatti presenti nel dizionario
                    for nome, informazioni in self.nome.items(): 
                        file.write(f"{nome}\n") # scrive il nome 
                        # scorre tutte le informazioni del singolo contatto
                        for chiave, valore in informazioni.items(): 
                            file.write(f"{chiave}: {valore}\n") # scrive tutte le informazioni per il singolo contatto appena visto 
                        file.write("\n")
            # se non è uno dei due formati richiesti 
            else:
                print("Formato file non supportato")
                return

            print(f"Rubrica salvata nel file {nome_file}")

    ''' metodo STAMPA, permette in base all'input di stampare tutte le informazioni di un contatto'''
    def STAMPA(self): 
        if len(self.nome) == 0: 
            print("La rubrica è vuota")
        else: 
            contatto = input("Quale contatto vuoi cercare? ") # input per il contatto che si vuole stampare
            # controlla che il contatto esista
            if contatto in self.nome: 
                print(f"Hai richiesto di vedere le informazioni di: {contatto}")
                for chiave, valore in self.nome[contatto].items(): 
                    print(f"{chiave}: {valore}") # print di ogni informazione 
            # se il contatto non esiste nella rubrica
            else:
                print(f"{contatto} non esiste in rubrica")