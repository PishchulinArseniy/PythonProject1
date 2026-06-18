#player
import arcade
import bullet as b
import constant

class Player():
    def __init__(self,sprite_center_x,
                 sprite_center_y,
                 health,
                 scale_sprite,
                 shoot_cooldown):
        self.sprite = arcade.Sprite()
        self.sprite.texture = arcade.make_circle_texture(20, arcade.color.GREEN)
        self.sprite.center_x = sprite_center_x
        self.sprite.center_y = sprite_center_y
        self.health = health

        self.player_list = arcade.SpriteList()
        self.player_list.append(self.sprite)

        self.bullets = []
        self.bullets_sprite_list = arcade.SpriteList()
        self.time_since_shot = 0
        self.shoot_cooldown_player = shoot_cooldown

        self.left_pressed = False
        self.right_pressed = False
        self.up_pressed = False
        self.down_pressed = False


    def on_key_press(self,key,modifiers):
        if key in [arcade.key.UP, arcade.key.W]:
            self.up_pressed = True
        elif key in [arcade.key.DOWN, arcade.key.S]:
            self.down_pressed = True
        elif key in [arcade.key.LEFT, arcade.key.A]:
            self.left_pressed = True
        elif key in [arcade.key.RIGHT, arcade.key.D]:
            self.right_pressed = True


    def on_key_release(self, key, modifiers):
        if key in [arcade.key.UP, arcade.key.W]:
            self.up_pressed = False
        elif key in [arcade.key.DOWN, arcade.key.S]:
            self.down_pressed = False
        elif key in [arcade.key.LEFT, arcade.key.A]:
            self.left_pressed = False
        elif key in [arcade.key.RIGHT, arcade.key.D]:
            self.right_pressed = False

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            self.shoot(x, y)


    def shoot(self, nd_x, nd_y):
        if self.time_since_shot >= self.shoot_cooldown_player:
            new_bullet = b.Bullet(self.sprite.center_x,
                                  self.sprite.center_y,
                                  nd_x,
                                  nd_y,
                                  True,
                                  constant.SPEED_BULLET_PLAYER,
                                  constant.TIME_LIFE_BULLET_PLAYER,
                                  constant.PLAYER_DAMAGE)
            self.time_since_shot = 0
            self.bullets.append(new_bullet)
            self.bullets_sprite_list.append(new_bullet.sprite)
            return True
        return False


    def take_damage_player(self,damage):
        self.health -= damage
        if self.health <= 0:
            self.sprite.kill()
            arcade.exit()
            return True
        return False


    def check_bullet_collisions_walls(self, walls):
        for bullet in self.bullets:
            if bullet.check_bullet_collisions_walls(bullet.sprite, walls):
                self.bullets_sprite_list.remove(bullet.sprite)
                self.bullets.remove(bullet)

    def check_bullet_collisions_enemies(self, enemies, enemies_sprite_list):
        for bullet in self.bullets:
            hit_list = arcade.check_for_collision_with_list(bullet.sprite, enemies_sprite_list)
            if hit_list:
                for enemy_sprite in hit_list:
                    for enemy in enemies:
                        if enemy.sprite == enemy_sprite:
                            enemy.take_damage_enemy(25)
                            break
                self.bullets_sprite_list.remove(bullet.sprite)
                self.bullets.remove(bullet)


    # def check_player_collisions_bullet(self,bullet,player):
    #     if bullet.check_enemy_collisions_bullet(bullet.sprite,player.sprite):
    #         player.take_damage_bullet(self,constant.ENEMY_DAMAGE)


    def update(self,movement_speed,delta_time=1/60):
        self.time_since_shot +=delta_time

        for bullet in self.bullets[:]:
            bullet.update(delta_time)
            if bullet.age >= bullet.time_life_bullet:
                self.bullets_sprite_list.remove(bullet.sprite)
                self.bullets.remove(bullet)

        self.sprite.change_x = 0
        self.sprite.change_y = 0

        if self.up_pressed and not self.down_pressed:
            self.sprite.change_y = movement_speed
        elif self.down_pressed and not self.up_pressed:
            self.sprite.change_y = -movement_speed

        if self.left_pressed and not self.right_pressed:
            self.sprite.change_x = -movement_speed
        elif self.right_pressed and not self.left_pressed:
            self.sprite.change_x = movement_speed

        self.sprite.center_x += self.sprite.change_x
        self.sprite.center_y += self.sprite.change_y


    def draw(self  )   :
        self.player_list.draw()
        self.bullets_sprite_list.draw()