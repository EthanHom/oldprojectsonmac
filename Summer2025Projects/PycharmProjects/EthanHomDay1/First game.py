import arcade
import random

COIN_COUNT = 50
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
MOVEMENT_SPEED = 5

# Screen now 800, 600
# Full_screen = 1920, 975

# initialize the variables
class MyGame(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.player_list = None
        self.coin_list = None
        self.player_sprite = None
        self.coin = None
        self.score = 0
        # self.set_mouse_visible(False)
        arcade.set_background_color(arcade.color.AIR_SUPERIORITY_BLUE)

     # load your sprites here
    def setup(self):
        self.player_list = arcade.SpriteList()
        self.coin_list = arcade.SpriteList()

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
        self.physics_engine = arcade.PhysicsEngineSimple(self.player_sprite, self.coin_list)

        # for i in range(COIN_COUNT):
        #     self.coin = arcade.Sprite("coin_11.png", 0.2)
        #     self.coin.center_x = 150
        #     self.coin.center_y = 150
        #     self.coin_list.append(self.coin)


    # draw the list of sprites
    def on_draw(self):
        arcade.start_render()
        self.coin_list.draw()
        self.player_list.draw()
        output = f"Score: {self.score}"
        arcade.draw_text(output, 10, 20, arcade.color.WHITE, 14)

# this part is for player motion
#     def on_mouse_motion(self, x, y, dx, dy):
#         self.player_sprite.center_x = x
#         self.player_sprite.center_y = y

    def on_key_press(self, key, modifiers):
        """Called whenever a key is pressed. """
        if key == arcade.key.W:
            self.player_sprite.change_y = MOVEMENT_SPEED
        elif key == arcade.key.S:
            self.player_sprite.change_y = -MOVEMENT_SPEED
        elif key == arcade.key.A:
            self.player_sprite.change_x = -MOVEMENT_SPEED
        elif key == arcade.key.D:
            self.player_sprite.change_x = MOVEMENT_SPEED

    def on_key_release(self, key, modifiers):
        """Called when the user releases a key. """
        if key == arcade.key.W or key == arcade.key.S:
            self.player_sprite.change_y = 0
        elif key == arcade.key.A or key == arcade.key.D:
            self.player_sprite.change_x = 0

    def update(self, delta_time):
        # self.coin_list.update()
        # coins_hit_list = arcade.check_for_collision_with_list(self.player_sprite, self.coin_list)
        # # ^score tracking and collision
        #
        # for coin in coins_hit_list:
        #     coin.kill()
        #     self.score += 1
        self.physics_engine.update()


def main():
    window = MyGame(800, 600, "doesn't matter")
    window.setup()
    arcade.run()

if __name__ == '__main__':
    main()