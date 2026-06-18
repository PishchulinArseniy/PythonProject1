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
                 time_life_bullet,
                 damage):
        self.sprite = arcade.Sprite()
        self.sprite.center_x = start_x
        self.sprite.center_y = start_y

        if visible:
            self.sprite.texture = arcade.make_circle_texture(8, arcade.color.YELLOW)
            self.sprite.visible = True
        else:
            self.sprite.texture = arcade.make_circle_texture(4, arcade.color.BLACK)
            self.sprite.visible = False

        self.damage = damage
        self.speed = speed
        self.time_life_bullet = time_life_bullet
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

