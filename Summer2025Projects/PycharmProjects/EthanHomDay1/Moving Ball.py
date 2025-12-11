import arcade

def draw_ball(x):
    arcade.draw_circle_filled(1+x, 1+x, 75, arcade.color.BLUE)
    arcade.draw_circle_filled(600 - x, 1 + x, 75, arcade.color.BLUE)

def move(delta_time):
    arcade.start_render()
    draw_ball(move.value)
    move.value += 1
move.value = 50

def main():
    arcade.open_window(600, 600, "Ethan's Window")
    arcade.set_background_color(arcade.color.AIR_SUPERIORITY_BLUE)
    arcade.schedule(move, 1/60)
    arcade.run()

if __name__ == '__main__':
    main()