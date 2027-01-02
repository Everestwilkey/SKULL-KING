class Game: 
    round = 0
    person_count = 0
    players = []

    # this might be somthing to look at becuase we reuse this all the time.
    # def loop_players(self):
    #     for player in self.players
    #     return player

    # this is the set up for the pregame to know how many players.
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
    # this is the way to creat player class all that is needed is the name of the player 
    def create_all_players(self):
        for number in range(self.person_count):
            name = input("Enter name: ")
            self.players.append(Player(name))

    # sets bets for the round 
    def set_bets(self):
        for player in self.players:
            try:
                bet = int(input("Enter the number you want to bet: "))
                player.bet = bet
                continue
            except ValueError:
                print("Invalid input. please enter a number")

    # this is how to account for who won and made there bets
    def bet_accounting(self):
        for player in self.players:
            won = int(input(f"enter how many bets {player.name} win: "))
            if won == player.bet:
                player.total += (won * 20)
                print(player.total)
                continue
            else:
                  # there is a bug here that needs to be fixed because if the player bet 1 and won 0 it will subtract 10 from the total but if they bet 0 and won 1 it will add 10 to the total.
                  if player.bet == 0:
                    player.total -= (10 * (player.bet))
                    print(player.bet - won)
                    print(player.total)
                    continue
                  player.total -= (10 * (won - player.bet))
                  print(player.bet - won)
                  print(player.total)
                  continue
    
    #this is the higher level function to run one round    
    def game_round(self):
        self.setbets(self)

    # constructor for the game class 
    def __init__(self):
        self.set_up_number_of_players()
        self.create_all_players()
        self.set_bets()
        self.bet_accounting()
      
        
# TODO move this to new file   
class Player:
    def __init__(self, name):
        self.name = name
    total = 0
    bet = None

def main():
    game = Game()
main()