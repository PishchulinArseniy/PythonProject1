import arcade
import bullet
import constant
import enemy

class Player():
    def __init__(self,sprite_center_x,sprite_center_y,health,scale_sprite):
        self.sprite = arcade.Sprite(r"C:\спрайтыы\Screenshot_9.png", scale_sprite)
        self.sprite.center_x = sprite_center_x
        self.sprite.center_y = sprite_center_y
        self.health = health

        self.player_list = arcade.SpriteList()
        self.player_list.append(self.sprite)

        self.bullets = arcade.SpriteList()

        self.left_pressed = False
        self.right_pressed = False
        self.up_pressed = False
        self.down_pressed = False


    def on_key_press(self,key,modifiers):
        if key == arcade.key.UP:
            self.up_pressed = True
        if key == arcade.key.DOWN:
            self.down_pressed = True
        if key == arcade.key.LEFT:
            self.left_pressed = True
        if key == arcade.key.RIGHT:
            self.right_pressed = True


    def on_key_release(self, key, modifiers):
        if key == arcade.key.UP:
            self.up_pressed = False
        if key == arcade.key.DOWN:
            self.down_pressed = False
        if key == arcade.key.LEFT:
            self.left_pressed = False
        if key == arcade.key.RIGHT:
            self.right_pressed = False

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            self.shoot(x, y)


    def shoot(self, nd_x, nd_y):
        new_bullet = bullet.Bullet(self.sprite.center_x, self.sprite.center_y, nd_x, nd_y,
                                   True,constant.SPEED_BULLET_PLAYER,constant.TIME_LIFE_BULLET_PLAYER)
        self.bullets.append(new_bullet)


    def check_bullet_collisions_walls(self, walls):
        for bullet in self.bullets:
            if bullet.check_wall_collision_walls(walls):
                bullet.kill()

    def check_bullet_collisions_enemies(self, enemies):
        for bullet in self.bullets:
            if bullet.check_wall_collision_enemies(enemies):
                enemy.take_damage(constant.PLAYER_DAMAGE)

    def update(self,movement_speed,delta_time=1/60):
        for bullet in self.bullets:
            bullet.update(1/60)
        self.sprite.change_x = 0
        self.sprite.change_y = 0

        if self.up_pressed:
            self.sprite.change_y = movement_speed
        if self.down_pressed:
            self.sprite.change_y = -movement_speed
        if self.left_pressed:
            self.sprite.change_x = -movement_speed
        if self.right_pressed:
            self.sprite.change_x = movement_speed

        self.sprite.center_x += self.sprite.change_x
        self.sprite.center_y += self.sprite.change_y


    def draw(self  )   :
        self.player_list.draw()
        self.bullets.draw()