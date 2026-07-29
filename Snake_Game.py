import os

class Game:
    # O __init__ é executado quando criamos um novo Game.
    # Ele prepara as informações iniciais do jogo.
    def __init__(self, height, width):
        # Guarda a altura do tabuleiro dentro do objeto.
        self.height = height

        # Guarda a largura do tabuleiro dentro do objeto.
        self.width = width

        # Guarda a linha atual do X.
        self.snake_row = 5

        # Guarda a coluna atual do X.
        self.snake_column = 10


    # Mostra o estado atual do tabuleiro no terminal.
    def render(self):
        # A borda começa pelo canto superior esquerdo.
        border = "+"

        # Adiciona um traço para cada coluna do tabuleiro.
        for column_index in range(self.width):
            border += "-"

        # Adiciona o canto superior direito.
        border += "+"

        # Mostra a borda superior.
        print(border)


        # Este for percorre todas as linhas do tabuleiro.
        for row_index in range(self.height):
            # Toda linha interna começa com uma parede.
            row = "|"

            # Este for percorre todas as colunas da linha atual.
            for column_index in range(self.width):

                # Verifica se a posição atual é a posição do X.
                if (
                    row_index == self.snake_row
                    and column_index == self.snake_column
                ):
                    row += "X"

                # Caso não seja a posição do X, adiciona um espaço.
                else:
                    row += " "

            # Depois de percorrer todas as colunas,
            # fecha a linha com a parede direita.
            row += "|"

            # Mostra a linha completamente construída.
            print(row)

        # A borda inferior é igual à superior.
        print(border)


    # Move o X uma coluna para a direita.
    def move_right(self):
      if self.snake_column < self.width - 1:
            self.snake_column += 1
            
    # Move o X uma coluna para a esquerda.
    def move_left(self):
        if self.snake_column > 0 :
            self.snake_column -= 1

    # Move o X uma linha para cima.
    def move_up(self):
        if self.snake_row > 0 :
            self.snake_row -= 1

    # Move o X uma linha para baixo.
    def move_down(self):
        if self.snake_row < self.height - 1:
            self.snake_row += 1

# Cria um objeto da classe Game.
# O tabuleiro terá 10 linhas e 20 colunas.
game = Game(10, 20)


# Mantém o jogo funcionando continuamente.
while True:
    os.system("cls" if os.name == "nt" else "clear")
    # Mostra o tabuleiro na posição atual.
    game.render()

    # Pede um comando ao jogador.
    command = input(
        "Move (W/A/S/D) or Q to quit: "
    ).strip().lower()

    # Verifica qual comando foi digitado.
    match command:
        case "w":
            game.move_up()

        case "a":
            game.move_left()

        case "s":
            game.move_down()

        case "d":
            game.move_right()

        case "q":
            print("Game over!")
            break

        # O underline representa qualquer outro valor.
        case _:
            print("Invalid command!")