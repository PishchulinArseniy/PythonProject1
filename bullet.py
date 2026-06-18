import arcade
import math
class Bullet(arcade.Sprite):
    def __init__(self,start_x,start_y,end_x,end_y,visible,speed,time_life_bullet):
        super().__init__()
        self.center_x = start_x
        self.center_y = start_y
        self.visible = visible
        self.speed = speed
        self.time_life_bullet = time_life_bullet
        self.texture = arcade.make_circle_texture(8, arcade.color.BLACK)

        dx = end_x - start_x
        dy = end_y - start_y
        self.distance = math.sqrt(dx ** 2 + dy ** 2)
        if self.distance > 0:
            self.change_x = self.speed * dx / self.distance
            self.change_y = self.speed * dy / self.distance
        else:
            self.change_x = 0
            self.change_y = self.speed


    def update(self,delta_time):
        if self.age >= self.time_life_bullet:
            self.kill()
            self.time_since_shot = 0
        else:
            self.age += delta_time
            self.center_x += self.change_x
            self.center_y += self.change_y

    def check_bullet_collisions_walls(self, walls):
        hit_list = arcade.check_for_collision_with_list(self, walls)
        if hit_list:
            self.hit_wall = True
            return True
        return False


    def check_bullet_collisions_enemies(self, enemies):
        hit_list = arcade.check_for_collision_with_list(self, enemies)
        if hit_list:
            self.hit_enemies = True
            return True
        return False


    def check_bullet_collisions_player(self, player):
        hit_list = arcade.check_for_collision_with_list(self, player)
        if hit_list:
            self.hit_player = True
            return True
        return False
