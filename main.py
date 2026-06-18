#main
import arcade
import camera as c
import player as p
import enemy as e
import constant

class MyGame(arcade.Window):
    def __init__(self, width, height) :
        super( ) .__init__(width, height)
        arcade.set_background_color( arcade.color.WHITE)


    def setup(self) :

            self.camera = c.Camera (constant.SCREEN_WIDTH,
                                    constant.SCREEN_HEIGHT)

            self.player= p.Player(constant.PLAYER_APPEARANCE_X,
                                  constant.PLAYER_APPEARANCE_Y,
                                  constant.PLAYER_HEALTH,
                                  constant.SCALE_SPRITE_PLAYER,
                                  constant.SHOOT_COOLDOWN_PLAYER)

            self.tile_map = arcade.load_tilemap("C:\PythonProject\map\карта1.tmj", 1)
            self.scene = arcade.Scene.from_tilemap(self.tile_map)
            self.scene.add_sprite("Player", self.player.sprite)

            self.enemies = []
            self.enemies_sprite_list = arcade.SpriteList()
            self.enemy_physics_engines = []

            self.enemy = e.Enemy(constant.ENEMY_APPEARANCE_X,
                                 constant.ENEMY_APPEARANCE_Y ,
                                 constant.ENEMY_HEALTH,
                                 constant.MOVEMENT_SPEED_ENEMY,
                                 constant.ENEMY_DAMAGE,
                                 constant.ENEMY_AGR_RANGE,
                                 constant.SHOOT_COOLDOWN_ENEMY)
            self.enemies.append(self.enemy)
            self.enemies_sprite_list.append(self.enemy.sprite)



            self.player_physics_engine = arcade.PhysicsEngineSimple(self.player.sprite, self.scene["walls"])

            for self.enemy in self.enemies:
                physics = arcade.PhysicsEngineSimple(self.enemy.sprite, self.scene["walls"])
                self.enemy_physics_engines.append(physics)

            arcade.schedule(self.update, 1 / 60)


    def on_key_press(self, key, modifiers):
        self.player.on_key_press(key, modifiers)


    def on_key_release(self, key, modifiers):
        self.player.on_key_release(key, modifiers)


    def on_mouse_press(self, x, y, button, modifiers):
        world_x = x + self.camera.camera.position[0] - self.width/2
        world_y = y + self.camera.camera.position[1] - self.height/2
        self.player.on_mouse_press(world_x, world_y, button, modifiers)



    def update(self,delta_time):
        self.player.update(constant.MOVEMENT_SPEED_PLAYER)

        for enemy in self.enemies:
            enemy.update(constant.DELTA_TIME, self.player.sprite, self.scene["walls"])

        for enemy in self.enemies:
            for bullet in enemy.bullets:
                if arcade.check_for_collision(bullet.sprite, self.player.sprite):
                    if bullet.sprite.visible:
                        if arcade.check_for_collision(bullet.sprite, self.player.sprite):
                            self.player.take_damage_player(bullet.damage)
                            bullet.sprite.kill()
                            enemy.bullets.remove(bullet)
                            if bullet.sprite in enemy.bullets_sprite_list:
                                enemy.bullets_sprite_list.remove(bullet.sprite)

        self.player.check_bullet_collisions_walls(self.scene["walls"])
        self.player.check_bullet_collisions_enemies(self.enemies, self.enemies_sprite_list)


        self.player_physics_engine.update()
        for physics in self.enemy_physics_engines:
            physics.update()

        self.camera.scroll_to_player(self.player.sprite, constant.WORLD_WIDTH, constant.WORLD_HEIGHT)


    def on_draw(self) :
        self.clear()
        self.camera.use()
        self.scene.draw()
        self.enemies_sprite_list.draw()
        self.player.draw()
        for enemy in self.enemies:
            enemy.bullet_enemy_draw()


def main( ) :
    game = MyGame( constant.SCREEN_WIDTH, constant.SCREEN_HEIGHT)
    game.setup( )
    arcade.run()


if __name__ == "__main__":
    main()