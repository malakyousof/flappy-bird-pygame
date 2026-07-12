import pygame
import sys

class GameOver:
    def __init__(self, screen, background_surface, width, height, score):
        self.screen = screen
        self.width = width
        self.height = height
        self.score = score
        self.WHITE = (255, 255, 255)

        # freeze the last gameplay frame as the backdrop, dimmed slightly
        self.frozen_bg = background_surface.copy()
        dim = pygame.Surface((width, height))
        dim.set_alpha(120)
        dim.fill((0, 0, 0))
        self.frozen_bg.blit(dim, (0, 0))

        self.font = pygame.font.Font("assets/PixelPurl.ttf", 40)
        self.small_font = pygame.font.Font("assets/PixelPurl.ttf", 24)
        self.score_font = pygame.font.Font("assets/PixelPurl.ttf", 24)

        self.btn_normal = pygame.image.load("assets/pill_blue.png").convert_alpha()
        self.btn_hover = pygame.image.load("assets/pill_green.png").convert_alpha()

        btn_w, btn_h = self.btn_normal.get_size()
        self.play_again_button = pygame.Rect((width - btn_w) // 2, height // 2 + 60, btn_w, btn_h)

    def run(self):
        while True:
            self.screen.blit(self.frozen_bg, (0, 0))
            mouse = pygame.mouse.get_pos()

            lose_text = self.font.render("You Lose", True, self.WHITE)
            lose_rect = lose_text.get_rect(center=(self.width // 2, self.height // 3))
            self.screen.blit(lose_text, lose_rect)

            score_str = f"{self.score:02d}"
            score_text = self.score_font.render(f"Score: {score_str}", True, self.WHITE)
            score_rect = score_text.get_rect(center=(self.width // 2, self.height // 3 + 60))
            self.screen.blit(score_text, score_rect)

            hovering = self.play_again_button.collidepoint(mouse)
            btn_img = self.btn_hover if hovering else self.btn_normal
            self.screen.blit(btn_img, self.play_again_button.topleft)

            play_again_text = self.small_font.render("Play Again", True, self.WHITE)
            play_again_rect = play_again_text.get_rect(center=self.play_again_button.center)
            self.screen.blit(play_again_text, play_again_rect)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.play_again_button.collidepoint(mouse):
                        return "restart"

            pygame.display.update()