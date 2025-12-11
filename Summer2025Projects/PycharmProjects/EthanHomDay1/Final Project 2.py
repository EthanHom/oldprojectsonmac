import arcade
import random
import os

SPRITE_SCALING = 0.5

SCREEN_WIDTH = 1300
SCREEN_HEIGHT = 800

# These numbers represent "states" that the game can be in.
INSTRUCTIONS_PAGE_0 = 0
GAME_RUNNING = 2
GAME_OVER = 3

GAME_OVER_COINS = 40

#1440 x 900

class MyGame(arcade.Window):

    def __init__(self, screen_width, screen_height):
        super().__init__(screen_width, screen_height)
        file_path = os.path.dirname(os.path.abspath(__file__))
        os.chdir(file_path)
        arcade.set_background_color(arcade.color.BLACK)
        self.current_state = INSTRUCTIONS_PAGE_0
        self.player_list = None
        self.coin_list = None
        self.score = 0
        self.player_sprite = None
        self.instructions = []
        texture = arcade.load_texture("test123.png")
        self.instructions.append(texture)
        texture = arcade.load_texture("test123.png")
        self.instructions.append(texture)
        self.death_coin_list = None
        self.death_coin = None
        self.hp = 50

    def setup(self):
        # Sprite lists
        self.player_list = arcade.SpriteList()
        self.coin_list = arcade.SpriteList()
        self.death_coin_list = arcade.SpriteList()

        self.hp = 50
        self.score = 0

        # Set up the player
        self.score = 0
        self.player_sprite = arcade.Sprite("tanks_tankDesert1.png", 0.4)
        self.player_sprite.center_x = 50
        self.player_sprite.center_y = 50
        self.player_list.append(self.player_sprite)

        """
        This is where you put how many coins you want

        """

        for i in range(200):
            coin = arcade.Sprite("coin_11.png", 0.2)
            coin.center_x = random.randrange(SCREEN_WIDTH)
            coin.center_y = random.randrange(SCREEN_HEIGHT)
            self.coin_list.append(coin)
        self.set_mouse_visible(False)


        for e in range(GAME_OVER_COINS):
            death_coin = arcade.Sprite("coin_05.png", 0.2)
            death_coin.center_x = random.randrange(SCREEN_WIDTH)
            death_coin.center_y = random.randrange(SCREEN_HEIGHT)
            self.death_coin_list.append(death_coin)

    def draw_instructions_page(self, page_number):
        page_texture = self.instructions[page_number]
        arcade.draw_texture_rectangle(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2,
                                      page_texture.width,
                                      page_texture.height, page_texture, 0)

    def draw_game_over(self):
        output = "Game Over"
        arcade.draw_text(output, 660, 400, arcade.color.WHITE, 54)

        output = "Click to restart"
        arcade.draw_text(output, 750, 300, arcade.color.WHITE, 24)

    def draw_game(self):
        self.player_list.draw()
        self.coin_list.draw()
        self.death_coin_list.draw()

        output = f"Score: {self.score}"
        arcade.draw_text(output, 10, 20, arcade.color.WHITE, 14)
        put = f"HP: {self.hp}"
        arcade.draw_text(put, 10, 50, arcade.color.WHITE, 14)


    def on_draw(self):
        arcade.start_render()

        if self.current_state == INSTRUCTIONS_PAGE_0:
            self.draw_instructions_page(0)

        elif self.current_state == GAME_RUNNING:
            self.draw_game()

        else:
            self.draw_game()
            self.draw_game_over()

    def on_mouse_press(self, x, y, button, modifiers):
        if self.current_state == INSTRUCTIONS_PAGE_0:
            self.setup()
            self.current_state = GAME_RUNNING
        elif self.current_state == GAME_OVER:
            self.setup()
            self.current_state = GAME_RUNNING

    def on_mouse_motion(self, x, y, dx, dy):
        if self.current_state == GAME_RUNNING:
            self.player_sprite.center_x = x
            self.player_sprite.center_y = y

    def update(self, delta_time):

        if self.current_state == GAME_RUNNING:
            self.coin_list.update()
            self.player_list.update()
            self.death_coin_list.update()

            hit_list = arcade.check_for_collision_with_list(self.player_sprite, self.coin_list)
            death_coin_hit_list = arcade.check_for_collision_with_list(self.player_sprite, self.death_coin_list)

            for coin in hit_list:
                coin.kill()
                self.score += 1

            for death_coin in death_coin_hit_list:
                death_coin.kill()
                self.hp += -25

            if len(self.coin_list) == 0:
                self.current_state = GAME_OVER
                self.set_mouse_visible(True)

            if len(self.death_coin_list) == 38:
                self.current_state = GAME_OVER
                self.set_mouse_visible(True)


def main():
    MyGame(SCREEN_WIDTH, SCREEN_HEIGHT)
    arcade.run()


if __name__ == "__main__":
    main()