import arcade

def draw_tree():
    # trunk
    arcade.draw_rectangle_filled(100, 200, 32, 150, arcade.color.BROWN_NOSE)
    # triangles
    arcade.draw_triangle_filled(50, 215, 150, 215, 100, 320, arcade.color.ARMY_GREEN)
    arcade.draw_triangle_filled(50, 255, 150, 255, 100, 360, arcade.color.ARMY_GREEN)
    arcade.draw_triangle_filled(60, 295, 140, 295, 100, 400, arcade.color.ARMY_GREEN)

def draw_grass():
    arcade.draw_lrtb_rectangle_filled(0, 800, 175, 0, arcade.color.ARMY_GREEN)

def draw_ball(x):
    arcade.draw_circle_filled(50+x, 400, 75, arcade.color.ALLOY_ORANGE)

def on_mouse_press(x, y, button):
    if button == arcade.MOUSE_BUTTON_LEFT:
        print("Left mouse is being pressed", x, y)
    elif button == arcade.MOUSE_BUTTON_RIGHT:
        print("Right mouse is being pressed", x, y)

def move(delta_time):
    arcade.start_render()
    draw_grass()
    draw_tree()
    on_mouse_press(300,500)

    draw_ball(move.horizontalpos)
    move.horizontalpos += move.speed * delta_time * 5

    if move.horizontalpos + 50 + 75 > 600:
        move.speed *= -1

    if move.horizontalpos + 50 - 75 < 0:
        move.speed *= -1
move.horizontalpos = 50
move.speed = 50

def main():
    arcade.open_window(600, 600, "Ethan's Window")
    arcade.set_background_color(arcade.color.AIR_SUPERIORITY_BLUE)
    arcade.schedule(move, 1/60)
    arcade.run()

if __name__ == '__main__':
    main()