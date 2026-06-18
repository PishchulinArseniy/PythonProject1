#bullet
import arcade
import math

class Bullet():
    def __init__(self,start_x,
                 start_y,
                 end_x,
                 end_y,
                 visible,
                 speed,
                 damage,
                 color):
        self.sprite = arcade.Sprite()
        self.sprite.center_x = start_x
        self.sprite.center_y = start_y
        self.color = color
        if color == 1:
            self.sprite.texture = arcade.make_circle_texture(8, arcade.color.GREEN)
        else:
            self.sprite.texture = arcade.make_circle_texture(8, arcade.color.RED)
        if visible:
            self.sprite.visible = True
        else:
            self.sprite.visible = False

        self.damage = damage
        self.color = color
        self.speed = speed
        self.age = 0

        dx = end_x - start_x
        dy = end_y - start_y
        distance = math.sqrt(dx ** 2 + dy ** 2)
        if distance > 0:
            self.sprite.change_x = speed * dx / distance
            self.sprite.change_y = speed * dy / distance
        else:
            self.sprite.change_x = 0
            self.sprite.change_y = speed

    def update(self, delta_time):
        self.age += delta_time
        self.sprite.center_x += self.sprite.change_x
        self.sprite.center_y += self.sprite.change_y

    def check_bullet_collisions_walls(self,bullet_sprite, walls):
        hit_list = arcade.check_for_collision_with_list(bullet_sprite,walls)
        if hit_list:
            return True
        return False

