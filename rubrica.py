class Rubrica: 
    ''' inizializzazione ''' 
    def __init__(self):
        self.nome = {}
        self.aperta = False 
    ''' metodo APRI, permette di aprire un file esterno '''
    def APRI(self, nome_file):
        self.aperta = True # per il controllo che venga aperta prima di fare aggiungi  
        import json 
        with open(nome_file, "r") as file:
        # legge il contenuto del file inserito 
            self.nome = json.load(file)
        print(f"Ho aperto il file {nome_file}")
    ''' metodo AGGIUNGI, permette di aggiungere un elemento alla rubrica'''
    def AGGIUNGI(self): 
        # se non hai aperto il file: 
        if self.aperta == False: 
            print("Prima aprire una rubrica")
        # se il file è aperto: 
        else :
            print("Ora dovrai compilare un questonario con gli elementi principali del contatto che vuoi aggiungere alla rubrica.")
            nome = input("Nome: ")
            giorno = int(input("Giorno di nascita: "))
            mese = input("Mese di nascita: ")
            anno = int(input("Anno di nascita: "))
            età = int(input("Età: "))
            sesso = input("Sesso: ")
            mail = input("Mail: ")

            # permette di aggiungere al file json gli elementi inseriti nei parametri sopra 
            self.nome[nome] = { "giorno": giorno, "mese": mese, "età": eta, "sesso": sesso, "mail": mail}