from Jogo_Regras import JogoRegras

def mostrar_boas_vindas():
    navio = """
             |    |    |              
            )_)  )_)  )_)             
           )___))___))___)           
          )____)____)_____)\\        
        _____|____|____|____\\__     
-------\\                   /---------
 ^^^^^ ^^^^^^^^^^^^^^^^^^^^^
   ^^^^      ^^^^     ^^^    ^^
        ^^^^      ^^^
    """
    print("Bem-vindo ao Jogo de Batalha Naval!\n")
    print("Aqui está uma prévia do que você enfrentará:\n")
    print(navio)
    print("\nRegras do Jogo:")
    print("""
    1. O tabuleiro é de 15x15 células.
    2. Cada jogador possui uma esquadra de 10 navios, cada um com tamanho 2.
    3. Você e o computador posicionam seus navios no início.
    4. Cada turno, você escolhe uma célula para atacar.
    5. O critério de vitória é acertar pelo menos um tiro em cada navio da esquadra adversária, ou seja, 10 pontos.
    """)
    input("Pressione Enter para começar o jogo...")

if __name__== "__main__":
    mostrar_boas_vindas()
    jogo=JogoRegras()  #instancia classe JogoRegras
    jogo.iniciar_jogo()
