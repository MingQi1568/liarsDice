import random
class Game:
    def __init__(self, num_die = 5):
        self.p1_die = []
        self.p2_die = []
        self.num_die = [num_die] * 3
        self.current_player = random.choice([1, 2])
        self.previous_bet = (0, 0)
        self.start()
    def start(self):
        self.p1_die = sorted([random.randint(1,6) for _ in range(self.num_die[1])])
        self.p2_die = sorted([random.randint(1,6) for _ in range(self.num_die[2])])
    def switch_player(self):
        self.current_player = 1 if self.current_player == 2 else 2
    def get_current_player(self):
        return self.current_player
    def get_opponent_player(self):
        return 1 if self.current_player == 2 else 2
    def get_current_player_die(self):
        return self.p1_die if self.current_player == 1 else self.p2_die
    def get_opponent_player_die(self):
        return self.p2_die if self.current_player == 1 else self.p1_die
    #returns whether the bet was valid
    def make_bet(self, number, num_die):
        if number < 1 or number > 6 or num_die < 1:
            raise ValueError("Bet must be a number between 1-6 and a positive integer for number of dice.")
        if (num_die < self.previous_bet[1]) or (num_die == self.previous_bet[1] and number <= self.previous_bet[0]):
            raise ValueError("Bet must be higher than the previous bet.")
        self.previous_bet = (number, num_die)
        total = 0
        for i in self.p1_die + self.p2_die:
            if i == number:
                total += 1
        if total >= num_die:
            self.num_die[self.get_opponent_player()] -= 1
            return False
        else:
            self.num_die[self.current_player] -= 1
            return True
    def call_bluff(self):
        if self.previous_bet == (0, 0):
            raise ValueError("No previous bet to call bluff on.")
        total = 0
        for i in self.p1_die + self.p2_die:
            if i == self.previous_bet[0]:
                total += 1
        if total >= self.previous_bet[1]:
            self.num_die[self.get_opponent_player()] -= 1
            return False
        else:
            self.num_die[self.current_player] -= 1
            return True
    
    def is_game_over(self):
        return self.num_die[1] == 0 or self.num_die[2] == 0
    def get_winner(self):
        if self.num_die[1] == 0:
            return 2
        elif self.num_die[2] == 0:
            return 1
        else:
            return None