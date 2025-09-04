import game

class GameInterface:
    def __init__(self):
        self.game = game.Game()
        self.game.start()

    def display_state(self):
        print(f"Player 1 Die: {self.game.get_current_player_die() if self.game.get_current_player() == 1 else 'Hidden'}")
        print(f"Player 2 Die: {self.game.get_current_player_die() if self.game.get_current_player() == 2 else 'Hidden'}")
        print(f"Previous Bet: {self.game.previous_bet if self.game.previous_bet != (0, 0) else 'None'}")
        print(f"Current Player: Player {self.game.get_current_player()}")

    def prompt_bet(self):
        while True:
            try:
                bluff = input(f"Player {self.game.get_current_player()}, do you want to call bluff? (y/n): ").strip().lower()
                if bluff == 'y':
                    return (None, None)  # Indicate bluff call
                elif bluff != 'n':
                    print("Invalid input. Please enter 'y' or 'n'.")
                    continue
                number = int(input("Enter the die number you are betting on (1-6): "))
                num_die = int(input("Enter the number of dice you are betting (1 or more): "))
                if number < 1 or number > 6 or num_die < 1:
                    raise ValueError
                return number, num_die
            except ValueError:
                print("Invalid input. Please enter a number between 1-6 for die and a positive integer for number of dice.")

    def play(self):
        while not self.game.is_game_over():
            try:
                self.display_state()
                number, num_die = self.prompt_bet()
                if number is None and num_die is None:
                    if self.game.call_bluff():
                        print(f"Player {self.game.get_current_player()} called bluff and won!")
                    else:
                        print(f"Player {self.game.get_current_player()} called bluff and lost!")
                    return None, None
                elif self.game.make_bet(number, num_die):
                    print(f"Player {self.game.get_current_player()} won the bet!")
                else:
                    print(f"Player {self.game.get_current_player()} lost the bet!")
                self.game.switch_player()
            except ValueError as e:
                print(e)
        winner = self.game.get_winner()
        print(f"Game Over! Player {winner} wins!")

if __name__ == "__main__":
    interface = GameInterface()
    interface.play()