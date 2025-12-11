import arcade

SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480

Full_screen = 1920, 975


class Ball:
    def __init__(self, position_x, position_y, radius, color):
        self.position_x = position_x
        self.position_y = position_y
        self.radius = radius
        self.color = color
    def draw(self):
        arcade.draw_circle_filled(self.position_x, self.position_y, self.radius, self.color)

class MyGame(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.set_mouse_visible(False)
        arcade.set_background_color(arcade.color.AIR_SUPERIORITY_BLUE)
        self.ball = Ball(50, 50, 15, arcade.color.ALLOY_ORANGE)

    def on_draw(self):
        arcade.start_render()
        self.ball.draw()

    def on_key_press(self, key, modifiers):
        print(key)
        if key == arcade.key.LEFT:
            # TODO move ball to left by updating self.ball.position_x

        if key == arcade.key.RIGHT:
            # TODO move ball to right

        if key == arcade.key.UP:
            # TODO move ball to right

        if key == arcade.key.DOWN:
            # TODO move ball to right

    # def on_mouse_motion(self, x: float, y: float, dx: float, dy: float):
    #     print(x,y)
    #     self.ball.position_x = x
    #     self.ball.position_y = y
def main():
    window = MyGame(640, 480, "doesn't matter")
    arcade.run()

if __name__ == '__main__':
    main()

""""
keyboard press function

def on_key_press(self,key.modifiers)
    if key == arcade.key.LEFT:
        you do something
    if key == arcade.key.RIGHT:
        you do something

Mouse click function

def on_mouse_press(self,x,y,button.modifiers)
    if button == arcade.MOUSE_BUTTON_LEFT:
        you do something
    if button == arcade.MOUSE_BUTTON_RIGHT:
        you do something
"""