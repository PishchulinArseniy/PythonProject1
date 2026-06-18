import arcade
import bullet
import math
import constant
import player
class Enemy():
    def __init__(self,x,y,health,speed,damage,agr_range):
        self.sprite = arcade.Sprite()
        self.sprite.texture = arcade.make_circle_texture(20, arcade.color.RED)
        # self.sprite.center_x = enemy.center_x
        # self.sprite.center_y = sprite.center_y

        self.health = health
        self.speed = speed
        self.damage = damage
        self.agr_range = agr_range
        #self.attack_range = 300  # Дальность атаки (для стрельбы - больше)

        # Для стрельбы
        self.bullets = arcade.SpriteList()  # Свои пули
        self.shoot_cooldown = 1.5
        self.visibility_cooldown = 0.3 # Задержка между выстрелами (секунды)
        self.time_since_shot = 0
        self.time_since_visibility = 0
        self.bullet_speed = 5
        self.time_life_bullet_enemy =  self.agr_range/ self.bullet_speed

        # Состояние
        self.state = "patrol"
        #self.patrol_points = [(x - 100, y), (x + 100, y)]
        #self.current_patrol_index = 0

        # Видимость
        self.ray_steps = 20
        self.can_see_player = False

        # Память
        self.last_known_player_x = x
        self.last_known_player_y = y
        self.memory_timer = 0
        self.memory_duration = 10.0


    def Visibility(self, player, walls):
        if  self.visibility_cooldown > self.time_since_visibility:
            self.time_since_visibility = 0
            new_bullet_visibility = bullet.Bullet( self.sprite.center_x,self.sprite.center_y,player.sprite.center_x,player.sprite.center_y,
                                                   False,constant.SPEED_BULLET_VISIBILITY_ENEMY,self.time_life_bullet_visibility_enemy)
            self.bullets.append(new_bullet_visibility)
            for bullet in self.bullets:
                hit_wall = arcade.check_for_collision_with_list(bullet, walls)
                if hit_wall:
                    bullet.kill()
                    self.can_see_player = False
                else:
                    self.can_see_player = True


    def shoot(self, target):
        """Выстрел в сторону цели"""
        if self.time_since_shot >= self.shoot_cooldown:
            # Создаём пулю, летящую в игрока
            new_bullet = bullet.Bullet(
                self.center_x,
                self.center_y,
                target.center_x,
                target.center_y
            )
            self.bullets.append(new_bullet)
            self.time_since_shot = 0
            return True
        return False

    def update(self, delta_time, player_sprite, walls):
        """Основная логика"""
        if self.health <= 0:
            self.kill()
            return

        self.time_since_shot += delta_time
        self.time_since_visibility +=delta_time

        distance_to_player = math.sqrt(
            (self.center_x - player_sprite.center_x) ** 2 +
            (self.center_y - player_sprite.center_y) ** 2
        )

        # Проверяем видимость
        self.can_see_player = False
        if distance_to_player < self.agr_range:
            self.can_see_player = self.has_line_of_sight(player_sprite, walls)

        # Обновляем память
        if self.can_see_player:
            self.last_known_player_x = player_sprite.center_x
            self.last_known_player_y = player_sprite.center_y
            self.memory_timer = self.memory_duration

        # Состояния
        if self.can_see_player:
            if distance_to_player <= self.attack_range:
                self.state = "attack"
                # Стоим на месте и стреляем
                self.shoot(player_sprite)
            else:
                self.state = "chase"
        elif self.memory_timer > 0:
            self.state = "search"
            self.memory_timer -= delta_time
        else:
            self.state = "patrol"

        # Действия
        if self.state == "patrol":
            self.patrol()
        elif self.state == "chase":
            self.chase(player_sprite)
        elif self.state == "search":
            self.move_to(self.last_known_player_x, self.last_known_player_y)
        # В атаке стоим на месте

        # Обновляем свои пули
        self.bullets.update()

        # Проверяем столкновения со стенами
        self.check_wall_collisions(walls)

    def patrol(self):
        """Патрулирование"""
        if not self.patrol_points:
            return

        target = self.patrol_points[self.current_patrol_index]
        distance = math.sqrt(
            (self.center_x - target[0]) ** 2 +
            (self.center_y - target[1]) ** 2
        )

        if distance < 10:
            self.current_patrol_index = (self.current_patrol_index + 1) % len(self.patrol_points)
        else:
            self.move_to(target[0], target[1], speed_multiplier=0.5)

    def chase(self, player):
        """Преследование (приближается на дистанцию атаки)"""
        distance = math.sqrt(
            (self.center_x - player.center_x) ** 2 +
            (self.center_y - player.center_y) ** 2
        )

        # Держим дистанцию для стрельбы
        preferred_distance = self.attack_range * 0.7

        if distance > preferred_distance:
            self.move_to(player.center_x, player.center_y)
        elif distance < preferred_distance - 50:
            # Отходим если слишком близко
            dx = self.center_x - player.center_x
            dy = self.center_y - player.center_y
            dist = math.sqrt(dx ** 2 + dy ** 2)
            if dist > 0:
                self.center_x += self.speed * 0.5 * (dx / dist)
                self.center_y += self.speed * 0.5 * (dy / dist)

    def move_to(self, target_x, target_y, speed_multiplier=1.0):
        """Движение к точке"""
        dx = target_x - self.center_x
        dy = target_y - self.center_y
        distance = math.sqrt(dx ** 2 + dy ** 2)

        if distance > 5:
            speed = self.speed * speed_multiplier
            self.center_x += speed * (dx / distance)
            self.center_y += speed * (dy / distance)

    def take_damage(self, damage):
        """Получение урона"""
        self.health -= damage
        if self.health <= 0:
            self.kill()
            return True
        return False

    def check_wall_collisions(self, walls):
        """Столкновения со стенами"""
        hit_list = arcade.check_for_collision_with_list(self, walls)
        for wall in hit_list:
            if self.center_x < wall.center_x:
                self.center_x = wall.center_x - wall.width / 2 - 20
            else:
                self.center_x = wall.center_x + wall.width / 2 + 20

            if self.center_y < wall.center_y:
                self.center_y = wall.center_y - wall.height / 2 - 20
            else:
                self.center_y = wall.center_y + wall.height / 2 + 20

    def draw(self):
        """Отрисовка врага и его пуль"""
        self.sprite.draw()
        self.bullets.draw()