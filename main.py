import arcade
import bullet
import camera
import player
import enemy
import constant

class MyGame(arcade.Window):
    def __init__(self, width, height) :
        super( ) .__init__(width, height)
        arcade.set_background_color( arcade.color.WHITE)


    def setup(self) :
            self.camera1 = camera.Camera (constant.SCREEN_WIDTH,constant.SCREEN_HEIGHT)

            self.player1= player.Player(constant.PLAYER_APPEARANCE_X,constant.PLAYER_APPEARANCE_Y,constant.PLAYER_HEALTH,constant.SCALE_SPRITE_PLAYER)
            self.tile_map = arcade.load_tilemap("C:\PythonProject\map\карта1.tmj", 1)

            self.enemies = arcade.SpriteList()

            # Создаём разных врагов
            enemy1 = enemy.Enemy(300, 300,100,5,25,30)
            self.enemies.append(enemy1.sprite)

            self.scene = arcade.Scene.from_tilemap(self.tile_map)
            self.scene.add_sprite("Player", self.player1.sprite)

            self.physics_engine = arcade.PhysicsEngineSimple(self.player1.sprite, walls=self.scene["walls"])
            self.camera1.scroll_to_player(self.player1.sprite,constant.WORLD_WIDTH,constant.WORLD_HEIGHT)
            arcade.schedule(self.update, 1 / 60)


    def on_key_press(self, key, modifiers):
        self.player1.on_key_press(key, modifiers)


    def on_key_release(self, key, modifiers):
        self.player1.on_key_release(key, modifiers)


    def on_mouse_press(self, x, y, button, modifiers):
        self.player1.on_mouse_press(x, y, button, modifiers)


    def update(self, delta_time=1/60):
        self.player1.update(constant.MOVEMENT_SPEED)
        for enemy in self.enemies:
            enemy.update(delta_time, self.player1.sprite, self.scene["walls"])
        self.player1.check_bullet_collisions(self.scene["walls"])
        for bullet in self.player1.bullets:
            hit_enemies = arcade.check_for_collision_with_list(bullet, self.enemies)
            for enemy in hit_enemies:
                enemy.take_damage(25)
                bullet.kill()

            # Проверяем попадания вражеских пуль в игрока
        for enemy in self.enemies:
            for bullet in enemy.bullets:
                if arcade.check_for_collision(bullet, self.player1.sprite):
                    # Урон игроку
                    self.player1.health -= enemy.damage
                    bullet.kill()
        self.physics_engine.update()
        self.camera1.scroll_to_player(self.player1.sprite, constant.WORLD_WIDTH, constant.WORLD_HEIGHT)


    def on_draw(self) :
        self.clear()
        self.camera1.use()
        self.scene.draw()
        self.player1.draw()
        for enemy in self.enemies:
            enemy.draw()


def main( ) :
    game = MyGame( constant.SCREEN_WIDTH, constant.SCREEN_HEIGHT)
    game.setup( )
    arcade.run()


if __name__ == "__main__":
    main()