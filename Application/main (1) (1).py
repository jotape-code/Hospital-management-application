from pessoa_princess1 import Pessoa
from paciente_princess import Paciente
from medico_princess import Medico
from ficha_princess import Ficha

def verifica_horarios(qtd_horarios):
    qtd_horarios = qtd_horarios.split()
    while not(4 <= len(qtd_horarios) <= 8):
       qtd_horarios = input("Quantidade de horários inválida. Digite novamente: ").split()
    
    while True:
        flag = True
        for i in range(len(qtd_horarios)):
           temp1 = list(map(int, qtd_horarios[i].split(":")))
           for j in range(i+1, len(qtd_horarios)):
               temp2 = list(map(int, qtd_horarios[j].split(":")))
               if temp1[0] == temp2[0] and temp1[1] == temp2[1]:
                   qtd_horarios = input("Dois horários são iguais. Digite novamente: ").split()
                   flag = False
                   break
           if flag == False:
                break
        if flag == True:
            break
    return qtd_horarios


#main
medicos = list()
pacientes = list()
consultas={}
opc = 0
while not(opc == 10):
    print("1 - Cadastrar médico")
    print("2 - Fazer ficha médica")
    print("3 - Agendar consulta")
    print("4 - Ver horários dos médicos")
    print("5 - Ver consultas marcadas")
    print("6 - Alterar dados cadastrais")
    print("7 - Cancelar consulta")
    print("8 - Ver ficha medica")
    print("9- Desligar Médico")
    print("10- sair")
    opc = int(input("Escolha uma das opções: "))
    match opc:

        case 1:
            #Solicita as informações básicas de cada médico
            horarios= dict()
            print("\n--- Cadastro de Médicos ---")
            nome=input("Nome:").upper().strip()
            idade=int(input("Qual sua idade:"))
            if idade<24:
                print("Muito jovem. Não pode ser cadastrado.")
                continue
            especializacao=input("Digite a especialização do médico: ").upper().strip()
            
            #Solicita a agenda do médico para cada dia da semana
            print("digitar horário - hora:minuto - ex: 09:45")
            for i in range(5):
                match i:
                    case 0:
                        hor = verifica_horarios(input("Digite os horários de Segunda-feira(No mínimo 4 e no máximo 8): "))
                        horarios["SEGUNDA-FEIRA"] = hor
                    case 1:
                        hor = verifica_horarios(input("Digite os horários de Terça-feira(No mínimo 4 e no máximo 8): "))
                        horarios["TERÇA-FEIRA"] = hor
                    case 2:
                        hor = verifica_horarios(input("Digite os horários de Quarta-feira(No mínimo 4 e no máximo 8): "))
                        horarios["QUARTA-FEIRA"] = hor
                    case 3:
                        hor = verifica_horarios(input("Digite os horários de Quinta-feira(No mínimo 4 e no máximo 8): "))
                        horarios["QUINTA-FEIRA"] = hor
                    case 4:
                        hor = verifica_horarios(input("Digite os horários de Sexta-feira(No mínimo 4 e no máximo 8): "))
                        horarios["SEXTA-FEIRA"] = hor
            
            #Cria uma instância de Medico e insere na lista medicos
            p1 = Medico(nome, idade, especializacao, horarios)
            medicos.append(p1)
        case 2:
            anamnese = []
            nome = input("Digite o nome do paciente que deseja fazer a ficha: ").upper().strip()
            idade = input("Digite a idade do paciente: ").strip()
            
            nome_pai = input("Digite o nome do pai do paciente: ").upper().strip()
            nome_mae = input("Digite o nome da mãe do paciente: ").upper().strip()
            cep = input("Digite o cep do paciente: ")
            cpf = input("Digite o cpf do paciente: ")
            ocupacao = input("Digite a ocupação paciente: ").upper().strip()
            ana = input("Digite o problema do paciente: ").upper().strip()
            anamnese.append(ana)
            
            
            #Cria uma instância de Ficha
            f1 = Ficha(nome_pai, nome_mae, cep, cpf, ocupacao, anamnese)
            #Cria uma instância de Paciente e faz uma composição com a ficha
            p1 = Paciente(nome, idade, f1)
            pacientes.append(p1)
        case 3:
            nome_pac = input("Digite o nome do paciente que deseja realizar uma consulta: ").upper().strip()
            #Verifica se o paciente está cadastrado e exibe sua informações e ficha
            flag1 = True
            for paciente in pacientes:
                if paciente.nome == nome_pac:
                    print(paciente)
                    print(paciente.ficha)
                    print("-" * 30)
                    flag1 = False
            if flag1:
                print("Paciente não cadastrado")
                print("-" * 30)
                continue
            especialidade = input("Digite a especialidade médica mais recomendada para esse paciente: ").upper().strip()
            
            flag2 = True
            for medico in medicos:
                if medico.especializacao == especialidade:
                    flag2 = False
                    print(f"Nome do médico: {medico.nome}")
                    print(f"Especialidade: {medico.especializacao}")
                    for dia, hor in medico.horarios.items():
                        print(f"{dia}:")
                        for h in hor:
                            print(f"{h}")
                            print("-" * 30)
            if flag2:
                print("Especialidade não disponível")
                continue
            nome_med = input("Digite o nome do médico que deseja realizar a consulta: ").upper().strip()
            dia = input("Digite o dia da semana que deseja realizar a consulta: ").upper().strip()
            hora = input("Digite o horário que deseja realizar a consulta: ").strip()
            
            flag2 = True  
            for medico in medicos:
                if medico.nome == nome_med:
                    flag2 = False
                    if medico.altera_horario(dia, hora):
                        if nome_pac not in consultas.keys():
                            consultas[nome_pac] = []
                        consultas[nome_pac].append({"nome_medico": nome_med, "especialidade": especialidade, "dia da semana": dia, "hora": hora})
                       
            if flag2:
                print("medico não encontrado")
                print("-" * 30)
        case 4:
            print("-" * 30)
            print("1 - Ver horário por nome")
            print("2 - Ver horário por especialidade")
            opc2 = int(input())
            match opc2:
                case 1:   
                    nome = input("Digite o nome do médico que deseja consultar a agenda: ").upper().strip()
                    
                    flag = True
                    for medico in medicos:
                        if medico.nome == nome:
                            print(medico)
                            print("-" * 30)
                            flag = False
                    if flag:
                        print("Médico não cadastrado")
                        print("-" * 30)
                        continue
                case 2:
                    especialidade = input("Digite a especialidade desejada: ").upper().strip()
                    
                    flag = True
                    for medico in medicos:
                        if medico.especializacao == especialidade:
                            print(medico)
                            print("-" * 30)
                            flag = False
                    if flag:
                        print("Especialidade não disponível")
                        print("-" * 30)
        case 5:
            print("1 - Ver consultas por médico")
            print("2 - Ver consultas por paciente")
            opc2 = int(input())
            match opc2:
                case 1:
                    nome = input("Digite o nome do médico: ").upper().strip()
                    flag = True
                    for consulta in consultas.values():
                        for c in consulta:
                            if c["nome_medico"] == nome:
                                print(f"Nome do médico: {c['nome_medico']}")
                                print(f"Especialidade: {c['especialidade']}")
                                print(f"Dia da semana: {c['dia da semana']}")
                                print(f"Hora: {c['hora']}")
                                print("-" * 30)
                                flag = False
                    if flag:
                        print("Médico não cadastrado ou sem consultas marcadas")
                case 2:
                    nome = input("Digite o nome do paciente: ").upper().strip()
                    flag = True
                    if nome in consultas.keys():
                        for consulta in consultas[nome]:
                            print(f"Nome do médico: {consulta['nome_medico']}")
                            print(f"Especialidade: {consulta['especialidade']}")
                            print(f"Dia da semana: {consulta['dia da semana']}")
                            print(f"Hora: {consulta['hora']}")
                            print("-" * 30)
                            flag = False
                        
                    if flag:
                        print("Paciente não cadastrado ou sem consultas marcadas")
        case 6:
            nome = input("Digite o nome do paciente que deseja alterar os dados: ").upper()
            for paciente in pacientes:
                if paciente.nome == nome:
                    anamnese = []
                    for i in paciente.ficha.anamnese:
                        anamnese.append(i)
                    anamnese.append(input("Digite o novo problema relatado"))
                    f1 = Ficha(paciente.ficha.nome_pai, paciente.ficha.nome_mae, input("Digite o novo cep do paciente: ").upper(), paciente.ficha.cpf, input("Digite a nova ocupação do paciente: ").upper(), anamnese)  
                    paciente.ficha = f1
                    
        
        case 7:
            aux=0
            paciente_cancelamento=input("Qual paciente deseja cancelar a consulta: ").upper().strip()
            dia_cancelamento = input("Digite o dia da semana que deseja cancelar a consulta: ").upper().strip()
            horario_cancelamento=input("Qual horario deseja cancelar:").strip()
            medico_cancelamento = input("Digite o nome do médico que deseja cancelar a consulta: ").upper().strip()
            if paciente_cancelamento in consultas.keys():
                for k, v in consultas.items():
                    if k == paciente_cancelamento:
                        for i in range(len(v)):
                                if v[i]["dia da semana"] == dia_cancelamento and v[i]["hora"] == horario_cancelamento and v[i]["nome_medico"] == medico_cancelamento:
                                    v.pop(i)
                                    print("Consulta desmarcada")
                                    for medico in medicos:
                                        if medico.nome== medico_cancelamento:
                                            medico.retorna_horario(dia_cancelamento, horario_cancelamento)
                                            aux=1
                                            break
                                    break
                        break
            if aux==0:
                print("consulta nao encontrada")
        case 8:
            nome = input("Digite o nome do paciente que deseja ver a ficha médica: ").upper()
            for paciente in pacientes:
                if paciente.nome == nome:
                    print(paciente)
                    print(paciente.ficha)
                    print("-" * 30)
        case 9:
            aux=0
            medico_desligar=input("Qual medico deseja desligar:").upper().strip()
            for medico_indice in range(len(medicos)):
                    if medico_desligar==medicos[medico_indice].nome:
                        medicos.pop(medico_indice)
                        aux=1
                        print("Medico desligado")
                        break
            if aux==0:
                print("Medico não encontrado")
            print("-"*30)
      
      
            
            
            
            
            
            
                        
  
