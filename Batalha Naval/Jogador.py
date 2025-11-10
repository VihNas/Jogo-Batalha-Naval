import random
from Tabuleiro import Tabuleiro

class Jogador:
    def __init__(self,nome,eh_humano=True):
        self.nome=nome
        self.eh_humano=eh_humano
        self.acertos=0 #conta tiro
        self.tabuleiro= Tabuleiro()
        self.tiros_realizados=set()#rastreia os tiros feitos

    def posicionar_navios(self,navios):
        for navio in navios:
            while True:
                try:
                    linha=random.randint(0,14)
                    coluna= random.randint(0,14)
                    orientacao=random.choice(["horizontal","vertical"])
                    self.tabuleiro.adicionar_navio(navio,linha,coluna,orientacao)
                    break
                except ValueError:
                    continue

    def realizar_jogada(self,linha,coluna,oponente):
        resultado=oponente.tabuleiro.atacar(linha,coluna)

        if resultado== "Acertou!":
            self.acertos+=1 #conta 1 tiro
        return resultado

    def escolher_tiro(self):
        while True:
            linha,coluna=random.randint(0,14), random.randint(0,14)

            if (linha,coluna) not in self.tiros_realizados:
                self.tiros_realizados.add((linha,coluna))# Adiciona a posição ao conjunto de tiros realizados
                return linha,coluna
