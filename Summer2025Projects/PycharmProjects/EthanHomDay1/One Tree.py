import arcade


arcade.open_window(600, 600, "Ethan's Window")

arcade.set_background_color(arcade.color.AIR_SUPERIORITY_BLUE)

def draw_tree():
    # Draw the trunk
    arcade.draw_rectangle_filled(100, 200, 32, 150, arcade.color.BROWN_NOSE)
    # Draw three levels of triangles
    arcade.draw_triangle_filled(50, 215, 150, 215, 100, 320, arcade.color.ARMY_GREEN)
    arcade.draw_triangle_filled(50, 255, 150, 255, 100, 360, arcade.color.ARMY_GREEN)
    arcade.draw_triangle_filled(60, 295, 140, 295, 100, 400, arcade.color.ARMY_GREEN)


def draw_grass():
    # Draw the rectangle grass
    arcade.draw_lrtb_rectangle_filled(0, 800, 175, 0, arcade.color.ARMY_GREEN)



arcade.start_render()

draw_grass()

draw_tree()

arcade.finish_render()
arcade.run()