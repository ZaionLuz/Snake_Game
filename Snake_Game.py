class Game:
    def __init__(self, height, width):
        self.height = height
        self.width = width
        self.snake_row = 5
        self.snake_column = 10
        
    def render(self):
        border = "+"

        for column_index in range(self.width):
            border += "-"

        border += "+"
        print(border)

        for row_index in range(self.height):
            row = "|"

            for column_index in range(self.width):
                if row_index == self.snake_row and column_index == self.snake_column:
                    row += "X"
                else: 
                    row += " "

            row += "|"
            print(row)

        print(border)

    def move_right(self):
        self.snake_column +=1
    
    def move_left(self):
        self.snake_column -=1
    
    def move_up(self):
        self.snake_row -=1
    
    def move_down(self):
        self.snake_row +=1
        
game = Game(10, 20)
while True:
    game.render()

    command = input("Move (W/A/S/D) or Q to quit: ").strip().lower()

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

        case _:
            print("Invalid command!")


class Snake:
    def __init__(self, body, direction):
        self.body = body
        self.direction = direction
    
    