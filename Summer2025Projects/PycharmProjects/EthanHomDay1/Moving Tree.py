import arcade



def draw_tree(x):
    # Draw the trunk
    arcade.draw_rectangle_filled(100+x, 200, 32, 150, arcade.color.BROWN_NOSE)

    # Draw three levels of triangles
    arcade.draw_triangle_filled(50+x, 215, 150+x, 215, 100+x, 320, arcade.color.ARMY_GREEN)
    arcade.draw_triangle_filled(50+x, 255, 150+x, 255, 100+x, 360, arcade.color.ARMY_GREEN)
    arcade.draw_triangle_filled(60+x, 295, 140+x, 295, 100+x, 400, arcade.color.ARMY_GREEN)

def draw_grass():
    # Draw the rectangle grass
    arcade.draw_lrtb_rectangle_filled(0, 800, 175, 0, arcade.color.ARMY_GREEN)

def move(delta_time):
    arcade.start_render()
    draw_grass()
    draw_tree(move.value)
    move.value += 1
move.value = 50

def main():
    arcade.open_window(600, 600, "Ethan's Window")
    arcade.set_background_color(arcade.color.AIR_SUPERIORITY_BLUE)

   # draw_tree(50)
    #draw_tree(200)
    #draw_tree(350)
    arcade.schedule(move, 1/60)
  #  arcade.finish_render()
    arcade.run()

if __name__ == '__main__':
    main()