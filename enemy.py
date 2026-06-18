#enemy
import arcade
import bullet as b
import constant
import math


class Enemy():
    def __init__(self, x, y, health, speed, damage, agr_range, shoot_cooldown):
        self.sprite = arcade.Sprite()
        self.sprite.texture = arcade.make_circle_texture(20, arcade.color.RED)
        self.sprite.center_x = x
        self.sprite.center_y = y

        self.health = health
        self.speed = speed
        self.damage = damage
        self.agr_range = agr_range

        self.bullets = []
        self.bullets_sprite_list = arcade.SpriteList()
        self.shoot_cooldown_enemy = shoot_cooldown
        self.time_since_shot = shoot_cooldown

        self.visibility_cooldown = 0.5
        self.time_since_visibility = 0.5
        self.can_see_player = False
        self.visibility_ray = None

    def shoot(self, target_x, target_y):
        if self.time_since_shot >= self.shoot_cooldown_enemy and self.can_see_player:
            new_bullet = b.Bullet(
                self.sprite.center_x,
                self.sprite.center_y,
                target_x, target_y,
                True,
                constant.SPEED_BULLET_ENEMY,
                constant.ENEMY_DAMAGE,
                constant.COLOR_BULLET_ENEMY
            )
            self.bullets.append(new_bullet)
            self.bullets_sprite_list.append(new_bullet.sprite)
            self.time_since_shot = 0
            return True
        return False

    def take_damage_enemy(self, damage):
        self.health -= damage
        if self.health <= 0:
            self.sprite.kill()
            return True
        return False

    def bullet_enemy_draw(self):
        self.bullets_sprite_list.draw()

    def check_visibility(self, player_sprite, walls):
        if self.time_since_visibility >= self.visibility_cooldown:
            self.time_since_visibility = 0
            self.remove_visibility_ray()
            self.visibility_ray = b.Bullet(
                self.sprite.center_x,
                self.sprite.center_y,
                player_sprite.center_x,
                player_sprite.center_y,
                False,
                constant.SPEED_BULLET_VISIBILITY_ENEMY,
                0 ,constant.COLOR_BULLET_ENEMY )
            self.bullets.append(self.visibility_ray)
            self.bullets_sprite_list.append(self.visibility_ray.sprite)

    def update(self, delta_time, player_sprite, walls):
        if self.health <= 0:
            return False
        self.check_visibility(player_sprite, walls)
        self.time_since_shot += delta_time
        self.time_since_visibility += delta_time
        if self.visibility_ray:
            if arcade.check_for_collision_with_list(self.visibility_ray.sprite, walls):
                self.can_see_player = False
                self.remove_visibility_ray()
            elif arcade.check_for_collision(self.visibility_ray.sprite, player_sprite):
                self.can_see_player = True
                self.remove_visibility_ray()

        if self.can_see_player:
            self.shoot(player_sprite.center_x, player_sprite.center_y)

        for bullet in self.bullets:
            bullet.update(delta_time)

    def remove_visibility_ray(self):
        if self.visibility_ray:
            if self.visibility_ray.sprite in self.bullets_sprite_list:
                self.bullets_sprite_list.remove(self.visibility_ray.sprite)
            if self.visibility_ray in self.bullets:
                self.bullets.remove(self.visibility_ray)
            self.visibility_ray = None