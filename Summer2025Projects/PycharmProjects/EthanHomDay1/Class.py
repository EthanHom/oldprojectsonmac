class Player():
    def __init__(self):
        self.player = "Stephen Curry"
        self.gender = "Male"
        self.max_speed = 20
        self.min_speed = 10

    def name(self):
        print("Stephen Curry")
    def gender(self):
        print("Male")
    def max_speed(self):
        print("20")
    def min_speed(self):
        print("10")

def main():
    game_player = Player()
    game_player.name()
    game_player.gender()
    game_player.max_speed()
    game_player.min_speed()



if __name__ == '__main__':
    main()