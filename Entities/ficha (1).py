
class Ficha():
    def __init__(self,nome_pai,nome_mae, cep,cpf, ocupaçao, anamnese):
        self.nome_pai= nome_pai
        self.nome_mae= nome_mae
        self.cep= cep
        self.cpf= cpf
        self.ocupaçao= ocupaçao
        self.anamnese= anamnese
    def __str__(self):
        return f"Nome do Pai:{self.nome_pai}\nNome da Mãe: {self.nome_mae}\nCEP:{self.cep}\nCPF:{self.cpf}\nOcupação:{self.ocupaçao}\nProblema relatado: {self.anamnese}"
    def retorno_de_anamnese(self):
            return self.anamnese