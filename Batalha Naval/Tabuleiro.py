class Tabuleiro:
    def __init__(self):
        self.tabuleiro=[["🌊"]*15 for _ in range(15)] #matriz
        self.navios=[] #armazena as coordenadas dos navios

    def adicionar_navio(self, tamanho, linha, coluna, orientacao):
        if orientacao== "horizontal":#verifica se o navio cabe na horizontal

            if coluna+tamanho>15:
                raise ValueError

            for i in range(tamanho):
                if self.tabuleiro[linha][coluna+i]!= "🌊":#verifica se o espaço ta livre
                    raise ValueError
            navio=[(linha,coluna+i) for i in range(tamanho)]

        elif orientacao== "vertical":#verifica se o navio cabe na vertical
            if linha+tamanho>15:
                raise ValueError

            for i in range(tamanho):
                if self.tabuleiro[linha+i][coluna]!= "🌊":
                    raise ValueError

            navio=[(linha+i,coluna) for i in range(tamanho)]
        self.navios.append(navio)

        for (linha,coluna) in navio:#adiciona navio
            self.tabuleiro[linha][coluna]= "⛵"

    def mostrar_tabuleiro(self,ocultar_navios=False):
        for linha in self.tabuleiro:
            if ocultar_navios:
                print(" ".join("🌊" if celula== "🌊" else celula for celula in linha))
            else:
                print(" ".join(linha))

    def atacar(self,linha,coluna):
        if self.tabuleiro[linha][coluna]== "⛵":
            self.tabuleiro[linha][coluna]= "💥"

            for navio in self.navios:
                if (linha, coluna) in navio:
                    for (n_linha,n_coluna) in navio:
                        self.tabuleiro[n_linha][n_coluna] = "💥"
            return "Acertou!"

        elif self.tabuleiro[linha][coluna]== "🌊":
            self.tabuleiro[linha][coluna]= "❌"
            return "Errou!"
        return "Posição já atacada!"

    def navios_restantes(self):
        return sum(linha.count("⛵") for linha in self.tabuleiro)
