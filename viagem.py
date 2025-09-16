import random
import time
import sys
gm="""
            @@@@@@@@@             
           @@@@   @@@@            
           @@       @@@           
           @@@      @@            
           @@@@   @@@@            
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@"""
stn="""
            @@@@@@@@@@            
          @@@@@@@@@@@@@@          
         @@@@@@@@@@@@@@@@         
        @@@@@@@    @@@@@@         
        @@@@@@      @@@@@         
        @@@@@@@    @@@@@@         
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@"""
logo_ec="""       @@@@@@  @@@@@@@@@@         
   @@@@@@@@@@@@@@@@  @@@@@@   @@  
 @@@@@@@@@@@@@@@        @@@@  @@@@
@@@@@@@@@@@@@@@           @@ @@@@ 
@@@@@@@@@@@@@@     EC     @@ @@   
     @@@@@@@@@@           @@@@@   
        @@@@@@@@        @@@@@@    
          @@@@@@@@@@@@@@@@@@      
            @@@@@@@@@@@@@@@       
               @@@@@@@@@@         
                  @@@@@           """

class ViagemDeOuro:
    def __init__(self):
        self.prestigio = 5  # 0-10: crítico, 11-15: regular, 16-20: bom, 21+: excelente
        self.ferimentos = 0
        self.insubordinacoes = 0
        self.rotas = ["Atlântico", "Mediterrâneo", "Pacífico"]
        self.turnos_por_rota = [3, 5, 7]  # Turnos progressivos por rota
        self.rota_atual = 0
        self.dificuldade_base = 0  # Aumenta com rotas mais avançadas
        
        # Sistema de ordens com diferentes níveis de dificuldade e risco
        self.ordens_disponiveis = {
            "Atlântico": [
                {"texto": "Revisar cartas náuticas", "dificuldade": 1, "risco": 0},
                {"texto": "Exercício de manobra do leme", "dificuldade": 2, "risco": 1},
                {"texto": "Inspeção dos compartimentos", "dificuldade": 1, "risco": 0},
                {"texto": "Exercício de sobrevivência no mar", "dificuldade": 3, "risco": 2}
            ],
            "Mediterrâneo": [
                {"texto": "Simulação de combate a incêndio", "dificuldade": 3, "risco": 2},
                {"texto": "Exercício de navegação costeira", "dificuldade": 2, "risco": 1},
                {"texto": "Checagem da disciplina de bordo", "dificuldade": 2, "risco": 0},
                {"texto": "Treino de comunicação por bandeiras", "dificuldade": 2, "risco": 1},
                {"texto": "Simulação de abordagem", "dificuldade": 4, "risco": 3},
                {"texto": "Exercício de controle de avaria", "dificuldade": 3, "risco": 2}
            ],
            "Pacífico": [
                {"texto": "Operação de salvamento simulado", "dificuldade": 4, "risco": 3},
                {"texto": "Exercício de navegação astronômica", "dificuldade": 3, "risco": 1},
                {"texto": "Revisão da rotina de vigias", "dificuldade": 2, "risco": 0},
                {"texto": "Simulação de ataque pirata", "dificuldade": 4, "risco": 3},
                {"texto": "Exercício de evacuação de emergência", "dificuldade": 5, "risco": 4},
                {"texto": "Simulação de tempestade severa", "dificuldade": 4, "risco": 3},
                {"texto": "Treino de resgate em alto mar", "dificuldade": 5, "risco": 4},
                {"texto": "Exercício de combate a inundação", "dificuldade": 5, "risco": 4}
            ]
        }
        
        # Eventos que testam a liderança em cada rota
        self.eventos_por_rota = {
            "Atlântico": [
                "Nevoeiro denso reduz a visibilidade a poucos metros",
                "Pequena avaria no motor exige resposta coordenada",
                "Mar agitado desafia a estabilidade do navio",
                "Problemas na cozinha afetam o moral da tripulação"
            ],
            "Mediterrâneo": [
                "Exercício noturno de sinalização com falhas no equipamento",
                "Simulação de falha total de comunicação",
                "Calmaria prolongada que testa a vigilância da tripulação",
                "Conflito cultural entre tripulantes de diferentes nacionalidades",
                "Interceptação de mensagem codificada requer ação imediata"
            ],
            "Pacífico": [
                "Tempestade severa durante exercício de convés",
                "Fadiga generalizada por exercício prolongado",
                "Avistamento de navio não identificado gera tensão",
                "Falha no sistema de navegação principal",
                "Problemas no motor dianteiro durante manobra crítica",
                "Deserção de um guarda-marinha durante a noite",
                "Surto de doença alimentar afeta metade da tripulação"
            ]
        }

    def imprimir(self, texto, delay=0.005):
        # Simula a impressão lenta de terminais antigos
        for char in texto:
            print(char, end='', flush=True)
            time.sleep(delay)
        print()

    def obter_escolha(self, prompt, opcoes_validas):
        # Obtém e valida a escolha do jogador
        while True:
            try:
                escolha = input(prompt).strip().lower()
                if escolha in opcoes_validas:
                    return escolha
                else:
                    print(f"Opção inválida. Escolha entre: {', '.join(opcoes_validas)}")
            except EOFError:
                print("\nOperação cancelada. Tente novamente.")
            except KeyboardInterrupt:
                print("\n\nOperação abortada. Vejo-te em breve.")
                sys.exit(0)

    def introducao(self):
        self.imprimir(logo_ec)
        self.imprimir("ESTÚDIOS CAÇADOR Apresenta\n")
        self.imprimir("=" * 60)
        self.imprimir("                   VIAGEM DE OURO")
        self.imprimir("=" * 60)
        self.imprimir(f"{gm}")
        self.imprimir("Guarda-Marinha, você foi designado como 'Zero Um' para esta")
        self.imprimir("viagem de instrução. Como líder dos demais guardas-marinha,")
        self.imprimir("suas ordens determinarão o sucesso ou fracasso desta")
        self.imprimir("travessia de treinamento.")
        self.imprimir("")
        self.imprimir("Rota 1: Atlântico - 3 turnos (iniciação)")
        self.imprimir("Rota 2: Mediterrâneo - 5 turnos (avançado)") 
        self.imprimir("Rota 3: Pacífico - 7 turnos (especializado)")
        self.imprimir("")
        self.imprimir("Seu prestígio entre os pares influenciará diretamente")
        self.imprimir("a obediência às suas ordens. Liderança exemplar será")
        self.imprimir("premiada; indecisão ou incompetência, punida.")
        self.imprimir("")
        self.imprimir("Prestígio inicial: 5\n")
        self.imprimir("=" * 60)
        input("Pressione Enter para iniciar a viagem...")

    def mostrar_opcoes_ordem(self, rota):
        # Mostra as opções de ordens disponíveis para a rota atual
        self.imprimir("\nOpções de comando disponíveis:")
        ordens = self.ordens_disponiveis[rota]
        
        for i, ordem in enumerate(ordens, 1):
            risco_desc = " (baixo risco)" if ordem["risco"] <= 1 else " (risco moderado)" if ordem["risco"] <= 2 else " (alto risco)"
            self.imprimir(f"{i}. {ordem['texto']}{risco_desc}")
        
        self.imprimir("0. Delegar decisão (arriscado, mas pode preservar prestígio)")
        
        return len(ordens)

    def executar_delegacao(self, rota):
        # Executa quando o jogador escolhe delegar a decisão
        self.imprimir("\nVocê decide delegar a decisão para um subordinado.")
        
        # Chance de sucesso diminui com rotas mais difíceis
        chance_base = 0.7 - (self.rota_atual * 0.2)
        
        if random.random() < chance_base:
            self.imprimir("O subordinado escolhe sabiamente e o exercício é bem-sucedido.")
            self.prestigio += 1
            return True
        else:
            self.imprimir("A delegação falha - escolha inadequada gera problemas.")
            self.prestigio -= 1
            if random.random() < (0.3 + self.rota_atual * 0.1):
                self.imprimir("Incidente durante a execução da ordem delegada.")
                self.ferimentos += 1
            return False

    def executar_turno(self, rota, turno_atual, total_turnos):
        # Executa um turno com interação do jogador
        self.imprimir(f"\n--- {rota.upper()}: Turno {turno_atual}/{total_turnos} ---")
        self.imprimir(f"Prestígio: {self.prestigio} | Ferimentos: {self.ferimentos}")
        
        num_opcoes = self.mostrar_opcoes_ordem(rota)
        opcoes_validas = [str(i) for i in range(num_opcoes + 1)]
        
        escolha = self.obter_escolha("\nSua ordem (digite o número): ", opcoes_validas)
        
        if escolha == "0":
            # Delegação de decisão
            sucesso = self.executar_delegacao(rota)
            if not sucesso:
                return
        else:
            # Ordem específica escolhida
            ordem_escolhida = self.ordens_disponiveis[rota][int(escolha) - 1]
            self.imprimir(f"\nVocê ordena: {ordem_escolhida['texto']}")
            
            # Ajustar dificuldade com base na rota atual
            dificuldade_ajustada = ordem_escolhida['dificuldade'] + self.rota_atual
            
            # Testar obediência baseada no prestígio e dificuldade da ordem
            obedecem = self.testar_obediencia(dificuldade_ajustada)
            
            if obedecem:
                self.imprimir("A ordem é cumprida com presteza.")
                self.prestigio += 1
                
                # Verificar se há acidente (risco aumenta com rotas mais difíceis)
                risco_ajustado = ordem_escolhida['risco'] * (1 + self.rota_atual * 0.3)
                if risco_ajustado > 0 and random.random() < (risco_ajustado * 0.1):
                    self.imprimir("Incidente durante a execução: ferimento leve.")
                    self.ferimentos += 1
            else:
                self.insubordinacoes += 1
                self.imprimir("Hesitação e relutância no cumprimento da ordem.")
                
                # Maior chance de acidente em caso de insubordinação
                risco_ajustado = ordem_escolhida['risco'] * (1 + self.rota_atual * 0.3)
                if random.random() < (risco_ajustado * 0.2 + 0.2):
                    self.imprimir("Falha na execução resulta em ferimento.")
                    self.ferimentos += 1
                    self.prestigio -= 1
                else:
                    self.imprimir("Ordem executada com relutância, sem acidentes.")
                    self.prestigio -= 1
        
        # Evento aleatório de treinamento (mais frequente em rotas difíceis)
        chance_evento = 0.3 + (self.rota_atual * 0.15)
        if random.random() < chance_evento:
            self.executar_evento_aleatorio(rota)
        
        self.imprimir(f"\nResumo do turno: Prestígio {self.prestigio}, Ferimentos {self.ferimentos}")

    def executar_evento_aleatorio(self, rota):
        # Executa um evento aleatório com opções para o jogador
        evento = random.choice(self.eventos_por_rota[rota])
        self.imprimir(f"\n*** EVENTO INESPERADO: {evento} ***")
        
        # Opções de resposta ao evento
        self.imprimir("Como você responde?")
        self.imprimir("1. Agir com autoridade e decisão")
        self.imprimir("2. Consultar os subordinados antes de agir")
        self.imprimir("3. Adotar abordagem cautelosa e conservadora")
        
        resposta = self.obter_escolha("Sua resposta (1-3): ", ["1", "2", "3"])
        
        # A dificuldade do evento aumenta com rotas mais avançadas
        dificuldade_evento = self.rota_atual * 0.5
        
        if resposta == "1":
            # Resposta autoritária
            if self.prestigio >= (7 + self.rota_atual):
                self.imprimir("Sua autoridade resolve a situação com eficiência.")
                self.prestigio += 2
            else:
                self.imprimir("Falta de prestígio torna a abordagem autoritária ineficaz.")
                self.prestigio -= 1
                if random.random() < (0.3 + dificuldade_evento):
                    self.imprimir("Resistência à sua abordagem causa ferimento leve.")
                    self.ferimentos += 1
                    
        elif resposta == "2":
            # Resposta colaborativa
            if self.prestigio >= (5 + self.rota_atual):
                self.imprimir("Consulta aos subordinados gera solução eficaz.")
                self.prestigio += 1
            else:
                self.imprimir("Consulta é vista como indecisão, não como colaboração.")
                self.prestigio -= 1
                
        else:  # resposta == "3"
            # Resposta cautelosa
            if random.random() < (0.7 - dificuldade_evento):
                self.imprimir("Cautela evita problemas maiores.")
                # Efeito neutro no prestígio
            else:
                self.imprimir("Cautela excessiva é interpretada como fraqueza.")
                self.prestigio -= 1

    def evento_entre_rotas(self):
        # Evento especial entre rotas com decisão do jogador
        self.imprimir("\n*** PERÍODO ENTRE ROTAS ***")
        
        eventos = [
            "Conflito entre guardas-marinha requer mediação",
            "Falha de equipamento exige solução improvisada",
            "Mudança climática demanda ajuste de rotas",
            "Guarda-marinha adoece; decisão sobre quarentena necessária",
            "Problemas de supply exigem racionamento de recursos",
            "Recebimento de mensagem urgente do comando naval"
        ]
        
        evento = random.choice(eventos)
        self.imprimir(f"Evento: {evento}")
        
        self.imprimir("Como você procede?")
        self.imprimir("1. Impor solução imediata pela autoridade")
        self.imprimir("2. Convocar conselho para decisão coletiva")
        self.imprimir("3. Adiar decisão para avaliar melhor")
        
        resposta = self.obter_escolha("Sua abordagem (1-3): ", ["1", "2", "3"])
        
        # A dificuldade aumenta com rotas mais avançadas
        dificuldade_extra = self.rota_atual * 0.2
        
        if resposta == "1":
            if self.prestigio >= (8 - self.rota_atual):
                self.imprimir("Sua autoridade resolve a situação adequadamente.")
                self.prestigio += 1
            else:
                self.imprimir("Imposição sem prestígio suficiente gera resistência.")
                self.prestigio -= 1
                
        elif resposta == "2":
            if random.random() < (0.6 - dificuldade_extra):
                self.imprimir("Decisão coletiva é alcançada com sucesso.")
                self.prestigio += 1
            else:
                self.imprimir("Conselho não chega a consenso; situação se agrava.")
                self.prestigio -= 1
                
        else:  # resposta == "3"
            if random.random() < (0.5 - dificuldade_extra):
                self.imprimir("Adiamento prova-se sábio; situação se resolve sozinha.")
                self.prestigio += 1
            else:
                self.imprimir("Adiamento piora a situação; oportunidade perdida.")
                self.prestigio -= 1

    def jogar(self):
        self.introducao()
        
        for i, rota in enumerate(self.rotas):
            self.rota_atual = i
            turnos_nessa_rota = self.turnos_por_rota[i]
            
            self.imprimir(f"\n=== ETAPA {i+1}: TRAVESSIA DO {rota.upper()} ===")
            self.imprimir(f"Esta rota apresentará {turnos_nessa_rota} desafios.\n")
            
            for turno in range(1, turnos_nessa_rota + 1):
                self.executar_turno(rota, turno, turnos_nessa_rota)
                
                if self.prestigio <= 0:
                    self.imprimir("\n*** PRESTÍGIO ESGOTADO ***")
                    self.imprimir("A insubordinação generalizada torna impossível")
                    self.imprimir("qualquer comando. O exercício fracassou.")
                    self.mostrar_final()
                    return
                    
                elif self.ferimentos >= 3:
                    self.imprimir("\n*** FERIMENTOS GRAVES ***")
                    self.imprimir("Acidentes sucessivos incapacitam a tripulação.")
                    self.imprimir("A viagem deve ser abortada.")
                    self.mostrar_final()
                    return
            
            self.imprimir(f"\n=== FIM DA TRAVESSIA DO {rota.upper()} ===")
            self.imprimir(f"Prestígio atual: {self.prestigio}")
            self.imprimir(f"Ferimentos acumulados: {self.ferimentos}")
            
            # Evento entre rotas
            if i < len(self.rotas) - 1:
                self.evento_entre_rotas()
                if self.prestigio <= 0 or self.ferimentos >= 3:
                    self.mostrar_final()
                    return
        
        # Fim de jogo - todas as rotas concluídas
        self.imprimir("\n=== VIAGEM DE OURO CONCLUÍDA ===")
        self.imprimir(f"Prestígio final: {self.prestigio}")
        self.imprimir(f"Total de ferimentos: {self.ferimentos}")
        self.imprimir(f"Incidentes de insubordinação: {self.insubordinacoes}")
        
        self.mostrar_final()

    def testar_obediencia(self, dificuldade):
        # Base de 50% + bônus de prestígio - penalidade de dificuldade
        chance_base = 0.5 + (self.prestigio * 0.04) - (dificuldade * 0.08)
        return random.random() < max(0.1, min(0.9, chance_base))  # Limites entre 10% e 90%

    def mostrar_final(self):
        self.imprimir("\n" + "=" * 60)
        self.imprimir("                   RELATÓRIO FINAL")
        self.imprimir("=" * 60)
        
        # Avaliação baseada no prestígio final e ferimentos
        if self.prestigio >= 18 and self.ferimentos <= 1:
            self.imprimir("\nClassificação: DESEMPENHO EXCEPCIONAL")
            self.imprimir("Você demonstrou qualidades excepcionais de liderança.")
            self.imprimir("Seu prestígio entre os guarda-marinhas é incomparável.")
            self.imprimir("Declarado SEGUNDO TENENTE.")
            self.imprimir(stn)
            self.imprimir("\nRecomendação: Designação imediata para posto de comando.\n")
        elif self.prestigio >= 14 and self.ferimentos <= 2:
            self.imprimir("\nClassificação: DESEMPENHO SATISFATÓRIO")
            self.imprimir("Você provou ser um líder competente e capaz.")
            self.imprimir("Algumas dificuldades foram superadas com sucesso.")
            self.imprimir("Declarado SEGUNDO TENENTE.")
            self.imprimir(stn)
            self.imprimir("\nRecomendação: Designação para posto de oficial de quarto.\n")
        elif self.prestigio >= 10 or (self.prestigio >= 8 and self.ferimentos <= 2):
            self.imprimir("\nClassificação: DESEMPENHO REGULAR")
            self.imprimir("Sua liderança foi adequada mas com limitações.")
            self.imprimir("Declarado SEGUNDO TENENTE.")
            self.imprimir(stn)
            self.imprimir("\nRecomendação: Necessidade de aperfeiçoamento adicional e")
            self.imprimir("designação para posto operativo.\n")
        else:
            self.imprimir("\nClassificação: DESEMPENHO INSUFICIENTE")
            self.imprimir("Falta de prestígio e autoridade comprometeram a missão.")
            self.imprimir("Recomendação: Reavaliação da aptidão para comando.\n")
        
        self.imprimir("=" * 60)
        self.imprimir("                   FIM DA VIAGEM DE OURO")
        self.imprimir("=" * 60)
        self.imprimir("\n                   ESTÚDIOS CAÇADOR")
        self.imprimir("                   MMXXV")
        self.imprimir("\nDesenvolvido por:\nJoão C. T. Cordeiro\nEstudante de Engenharia Cartográfica e de Agrimensura")
        self.imprimir("Instituto Ciberespacial\nUniversidade Federal Rural da Amazônia\nBelém - PA")

        input("\nPressione qualquer tecla para desembarcar ao sistema...")

if __name__ == "__main__":
    jogo = ViagemDeOuro()
    jogo.jogar()