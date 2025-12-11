import arcade
import random

COIN_COUNT = 200
SCREEN_WIDTH = 1700
SCREEN_HEIGHT = 800
GAME_OVER_COINS = 40

# SCREEN_WIDTH = 640
# SCREEN_HEIGHT = 480
# Full_screen = 1920, 975

INSTRUCTIONS_PAGE_0 = 0
GAME_RUNNING = 2
GAME_OVER = 3


# initialize the variables

class MyGame(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.player_list = None
        self.coin_list = None
        self.player_sprite = None
        self.coin = None
        self.death_coin_list = None
        self.death_coin = None
        self.hp = 50
        self.score = 0
        self.set_mouse_visible(False)
        self.current_state = INSTRUCTIONS_PAGE_0
        self.instructions = []
        texture = arcade.load_texture("test123.png")
        self.instructions.append(texture)
        arcade.set_background_color(arcade.color.BLACK)


     # load your sprites here
    def setup(self):
        self.player_list = arcade.SpriteList()
        self.coin_list = arcade.SpriteList()
        self.death_coin_list = arcade.SpriteList()

        self.hp = 50
        self.score = 0

        self.player_sprite = arcade.Sprite("tanks_tankDesert1.png", 0.4)
        self.player_sprite.center_x = 50
        self.player_sprite.center_y = 50
        self.player_list.append(self.player_sprite)

        for i in range(COIN_COUNT):
            coin = arcade.Sprite("coin_11.png", 0.2)
            coin.center_x = random.randrange(SCREEN_WIDTH)
            coin.center_y = random.randrange(SCREEN_HEIGHT)
            self.coin_list.append(coin)

        for e in range(GAME_OVER_COINS):
            death_coin = arcade.Sprite("coin_05.png", 0.2)
            death_coin.center_x = random.randrange(SCREEN_WIDTH)
            death_coin.center_y = random.randrange(SCREEN_HEIGHT)
            self.death_coin_list.append(death_coin)


    def draw_game_over(self):
        output = "Game Over"
        arcade.draw_text(output, 240, 400, arcade.color.WHITE, 54)

        output = "Click to restart"
        arcade.draw_text(output, 310, 300, arcade.color.WHITE, 24)




    # draw the list of sprites
    def on_draw(self):
        arcade.start_render()
        self.coin_list.draw()
        self.player_list.draw()
        self.death_coin_list.draw()
        out = f"Score: {self.score}"
        put = f"HP: {self.hp}"
        arcade.draw_text(out, 10, 20, arcade.color.WHITE, 14)
        arcade.draw_text(put, 10, 50, arcade.color.WHITE, 14)

        if self.current_state == INSTRUCTIONS_PAGE_0:
            self.draw_instructions_page(0)

        elif self.current_state == GAME_RUNNING:
            self.setup()

        else:
            # self.setup()
            self.draw_game_over()


    def draw_instructions_page(self, page_number):
        """
        Draw an instruction page. Load the page as an image.
        """
        page_texture = self.instructions[page_number]
        arcade.draw_texture_rectangle(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2,
                                      page_texture.width,
                                      page_texture.height, page_texture, 0)




# this part is for player motion
    def on_mouse_motion(self, x, y, dx, dy):
        self.player_sprite.center_x = x
        self.player_sprite.center_y = y

        if self.current_state == INSTRUCTIONS_PAGE_0:
            self.setup()
            self.current_state = GAME_RUNNING
        elif self.current_state == GAME_OVER:
            # Restart the game.
            self.setup()
            self.current_state = GAME_RUNNING




    def update(self, delta_time):
        self.coin_list.update()
        self.death_coin_list.update()
        coins_hit_list = arcade.check_for_collision_with_list(self.player_sprite, self.coin_list)
        # ^score tracking and collision
        death_coin_hit_list = arcade.check_for_collision_with_list(self.player_sprite, self.death_coin_list)

        for coin in coins_hit_list:
            coin.kill()
            self.score += 1

        for death_coin in death_coin_hit_list:
            death_coin.kill()
            self.hp += -25



def main():
    window = MyGame(1700, 800, "doesn't matter")
    window.setup()
    arcade.run()




if __name__ == '__main__':
    main()