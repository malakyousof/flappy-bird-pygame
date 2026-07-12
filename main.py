import pygame
import sys
from menu import Menu
from background import Background
from bird import Bird
from pipegen import PipeGen
from gameover import GameOver

WIDTH, HEIGHT = 800, 650


class Game:
    def __init__(self, screen, background, font, score_font):
        self.screen = screen
        self.bg = background
        self.font = font
        self.score_font = score_font
        self.WHITE = (255, 255, 255)

        self.bird = Bird(
            150, 300,
            "E:\\games and stuff\\flappy bird\\assets\\bird-sprite.png",
            sound_path="E:\\games and stuff\\flappy bird\\assets\\Flappy-Birds-Wing(1).mp3",
            size=45,
            die_sound_path="E:\\games and stuff\\flappy bird\\assets\\Flappy Bird's Die.mp3"
        )
        self.pipes = PipeGen(WIDTH, HEIGHT, "E:\\games and stuff\\flappy bird\\assets\\Pipe-Flappy1..png")

        pygame.display.set_caption("malak's flappy bird")
        game_icon = pygame.image.load('E:\\games and stuff\\flappy bird\\assets\\bird-sprite.png')
        pygame.display.set_icon(game_icon)

    def run(self):
        running = True
        clock = pygame.time.Clock()
        while running:
            dt = clock.tick(50)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    self.bird.jump()

            self.bg.update()
            self.bg.draw(self.screen)

            self.bird.update(HEIGHT, self.pipes.score)
            self.pipes.update(dt, self.bird)

            self.pipes.draw(self.screen)
            self.bird.draw(self.screen)

            score_text = self.score_font.render(str(self.pipes.score), True, self.WHITE)
            score_rect = score_text.get_rect(midtop=(WIDTH // 2, 20))
            self.screen.blit(score_text, score_rect)

            if not self.bird.dead and self.pipes.check_collision(self.bird.rect):
                self.bird.dead = True
                if self.bird.die_sound:
                    self.bird.die_sound.play()

            if self.bird.dead:
                running = False

            pygame.display.flip()

        final_frame = self.screen.copy()
        return self.pipes.score, final_frame


if __name__ == "__main__":
    pygame.init()
    pygame.mixer.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    font = pygame.font.Font("E:\\games and stuff\\flappy bird\\assets\\FlappybirdyRegular.ttf", 36)
    score_font = pygame.font.SysFont(None, 48)

    pygame.mixer.music.load("E:\\games and stuff\\flappy bird\\assets\\monume-retro-arcade-game-music-547917.mp3")
    pygame.mixer.music.set_volume(0.25)
    pygame.mixer.music.play(-1)

    while True:
        menu = Menu(screen, font, WIDTH, HEIGHT)
        choice = menu.run()

        if choice == "play":
            background = Background(WIDTH, HEIGHT)
            game = Game(screen, background, font, score_font)
            final_score, final_frame = game.run()

            gameover = GameOver(screen, final_frame, WIDTH, HEIGHT, final_score)
            decision = gameover.run()