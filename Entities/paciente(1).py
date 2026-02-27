from pessoa_princess1 import Pessoa
class Paciente(Pessoa):
    def __init__(self,nome,idade,ficha):
        super().__init__(nome, idade)
        self.ficha=ficha 
   
