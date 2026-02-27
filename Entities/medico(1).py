from pessoa_princess1 import Pessoa
class Medico(Pessoa):
    def __init__(self,nome,idade,especializacao,horarios):
        super().__init__(nome,idade)
        self.especializacao=especializacao
        self.horarios=horarios
    
    def altera_horario(self,dia_consulta, hora_consulta):
        flag = 0
        for dia, horas in self.horarios.items():
            if dia == dia_consulta:
                flag += 1
                for hora in horas:
                    if hora_consulta == hora:
                        self.horarios[dia].remove(hora)
                        print("Consulta marcada")
                        return True
    def retorna_horario(self,dia_consulta, hora_consulta):
        self.horarios[dia_consulta].append(hora_consulta)

                    
    def __str__(self):
        
        horarios_formatados = (f"{chave} : {valor}\n" for chave, valor in self.horarios.items())
        
        return f"{self.nome} - {self.especializacao}\n Horários:\n {'--'.join(horarios_formatados)}"
        