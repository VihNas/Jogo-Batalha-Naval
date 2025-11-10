from Jogador import Jogador

class JogoRegras:
    def __init__(self):
        self.jogador_humano=Jogador("Você")
        self.jogador_computador=Jogador("Computador", eh_humano=False)
        self.navios=[2]*10#tamanho navios

    def iniciar_jogo(self):
        while True:
            print("=== Batalha Naval ===")
            print("As esquadras estão sendo posicionadas...")
            self.jogador_humano.posicionar_navios(self.navios)
            self.jogador_computador.posicionar_navios(self.navios)

            while True:#jogo começa com o computador
                if self.turno_computador():
                    print("O computador venceu! Boa sorte na próxima.")
                    break

                if self.turno_humano():
                    print("Parabéns, você venceu!")
                    break
            jogar_novamente=input("Deseja jogar novamente? ").strip().lower()

            if jogar_novamente!= 's':
                print("Obrigado por jogar!")
                break

    def turno_humano(self):
        print("\n=== Seu turno! ===")
        while True:
            try:
                linha=int(input("Linha (1 - 15): ").strip())-1
                coluna=int(input("Coluna (1 - 15): ").strip())-1

                if linha== -2 and coluna== -2:
                    print('=== Seu Tabuleiro ===')
                    self.jogador_humano.tabuleiro.mostrar_tabuleiro()
                    continue

                if linha== -3 and coluna== -3:
                    print('=== Tabuleiro do Computador! ===')
                    self.jogador_computador.tabuleiro.mostrar_tabuleiro()
                    continue

                if not (0<= linha<15 and 0<=coluna<15):
                    print('Coordenadas fora dos limites! Tente novamente.')
                    continue

                resultado=self.jogador_humano.realizar_jogada(linha,coluna,self.jogador_computador)
                print(f"Você atacou ({linha+1},{coluna+1}): {resultado}")

                if self.verificar_vitoria(self.jogador_humano):
                    return True

                if resultado!= "Acertou!":
                    break

            except ValueError:
                print('Entrada inválida! Por favor, tente novamente.')
            except Exception as e:
                print(f'Erro: {e}')
        return self.verificar_vitoria(self.jogador_computador)

    def turno_computador(self):
        print("\n=== Turno do computador! ===")
        while True:
            linha,coluna= self.jogador_computador.escolher_tiro()
            resultado=self.jogador_computador.realizar_jogada(linha,coluna, self.jogador_humano)
            print(f"Computador atacou ({linha}, {coluna}): {resultado}")

            if self.verificar_vitoria(self.jogador_computador):
                print('O computador venceu! Boa sorte na próxima vez.')
                return True

            if resultado!= "Acertou!":
                break
        return self.verificar_vitoria(self.jogador_humano)

    def verificar_vitoria(self, jogador):  # verifica se todos os navios do jogador foram eliminados
        return jogador.acertos==10
