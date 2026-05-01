import arcade
import random

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 800
SCREEN_TITLE = "Dodge the Blocks"

PLAYER_SPEED = 5
FALL_SPEED = 4

class Game(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        arcade.set_background_color(arcade.color.BLACK)

        self.player = None
        self.blocks = None
        self.score = 0
        self.game_over = False

    def setup(self):
        self.player = arcade.SpriteSolidColor(50, 50, arcade.color.BLUE)
        self.player.center_x = SCREEN_WIDTH // 2
        self.player.center_y = 50

        self.blocks = arcade.SpriteList()
        self.score = 0
        self.game_over = False

    def on_draw(self):
        self.clear()
        self.player.draw()
        self.blocks.draw()

        arcade.draw_text(f"Score: {self.score}", 10, 10, arcade.color.WHITE, 16)

        if self.game_over:
            arcade.draw_text("GAME OVER", 200, 400, arcade.color.RED, 30)

    def on_update(self, delta_time):
        if self.game_over:
            return

        # создаём блоки
        if random.randint(1, 20) == 1:
            block = arcade.SpriteSolidColor(40, 40, arcade.color.RED)
            block.center_x = random.randint(20, SCREEN_WIDTH - 20)
            block.center_y = SCREEN_HEIGHT
            self.blocks.append(block)

        # движение блоков
        for block in self.blocks:
            block.center_y -= FALL_SPEED

            if block.center_y < 0:
                block.remove_from_sprite_lists()
                self.score += 1

        # столкновения
        if arcade.check_for_collision_with_list(self.player, self.blocks):
            self.game_over = True

    def on_key_press(self, key, modifiers):
        if key == arcade.key.LEFT:
            self.player.change_x = -PLAYER_SPEED
        elif key == arcade.key.RIGHT:
            self.player.change_x = PLAYER_SPEED
        elif key == arcade.key.R and self.game_over:
            self.setup()

    def on_key_release(self, key, modifiers):
        if key in [arcade.key.LEFT, arcade.key.RIGHT]:
            self.player.change_x = 0

        self.player.center_x += self.player.change_x
        self.player.center_x = max(25, min(SCREEN_WIDTH - 25, self.player.center_x))


if __name__ == "__main__":
    game = Game()
    game.setup()
    arcade.run()