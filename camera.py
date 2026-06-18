import arcade

class Camera:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.camera = arcade.Camera2D()


    def scroll_to_player(self, player_sprite, world_width, world_height):
        camera_center_x = player_sprite.center_x
        camera_center_y = player_sprite.center_y
        if camera_center_x > world_width - self.width/2:
            camera_center_x = world_width - self.width/2
        if camera_center_x < self.width/2:
            camera_center_x= self.width/2
        if camera_center_y > world_height - self.height/2:
            camera_center_y= world_height - self.height/2
        if camera_center_y < self.height/2:
            camera_center_y = self.height/2
        # Плавное перемещение камеры (lerp для сглаживания)
        self.camera.position = arcade.math.lerp_2d(self.camera.position,(camera_center_x, camera_center_x),0.1)


    def use(self):
        self.camera.use()