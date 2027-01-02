class Game: 
    round = 0
    person_count = 0
    players = []


    def set_up_number_of_players(self):
        while True:
            try:
                num_of_players = int(input("Enter number of players: "))
                if num_of_players < 8 or num_of_players < 2:
                    self.person_count = num_of_players
                    break
                else:
                    print("please enter number between 2-8")    
            except ValueError:
                print("Invalid input. please enter a number")
    def create_all_players(self):
        for number in range(self.person_count):
            name = input("Enter name: ")
            self.players.append(Player(name))
    def setbets(self):
        for player in self.players:
            try:
                bet = int(input("Enter the number you want to bet: "))
                player.bet = bet
                continue
            except ValueError:
                print("Invalid input. please enter a number")
    
    def game_round(self):
        self.setbets(self)
        

    def __init__(self):
        self.set_up_number_of_players()
        self.create_all_players()
      
        
    
class Player:
    def __init__(self, name):
        self.name = name
    total = 0
    bet = None

def main():
    game = Game()
main()