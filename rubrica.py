class Rubrica: 
    def __init__(self):
        self.nome = {}
    def APRI(self, nome_file): 
        import json 
        with open(nome_file, "r") as file:
        # legge il contenuto del file inserito 
            self.nome = json.load(file)