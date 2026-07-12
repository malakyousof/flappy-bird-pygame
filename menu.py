import pygame
import sys

class Menu:
    def __init__(self, screen, font, width, height):
        self.screen = screen
        self.font = font
        self.width = width
        self.height = height
        self.WHITE = (255, 255, 255)

        self.bg = pygame.image.load("E:\\games and stuff\\flappy bird\\assets\\menu_bg.png").convert_alpha()
        self.bg = pygame.transform.scale(self.bg, (width, height))

        self.btn_normal = pygame.image.load("E:\\games and stuff\\flappy bird\\assets\\pill_blue.png").convert_alpha()
        self.btn_hover = pygame.image.load("E:\\games and stuff\\flappy bird\\assets\\pill_green.png").convert_alpha()

        logo_raw = pygame.image.load("E:\\games and stuff\\flappy bird\\assets\\flappy-bird-logo.png").convert_alpha()
        logo_scale = (width * 0.7) / logo_raw.get_width()
        logo_size = (int(logo_raw.get_width() * logo_scale), int(logo_raw.get_height() * logo_scale))
        self.logo = pygame.transform.scale(logo_raw, logo_size)
        self.logo_rect = self.logo.get_rect(center=(width // 2, height // 4))

        btn_w, btn_h = self.btn_normal.get_size()
        self.play_button = pygame.Rect((width - btn_w) // 2, height // 2, btn_w, btn_h)

    def run(self):
        while True:
            self.screen.blit(self.bg, (0, 0))
            mouse = pygame.mouse.get_pos()

            self.screen.blit(self.logo, self.logo_rect)

            hovering = self.play_button.collidepoint(mouse)
            btn_img = self.btn_hover if hovering else self.btn_normal
            self.screen.blit(btn_img, self.play_button.topleft)

            play_text = self.font.render("Play", True, self.WHITE)
            play_rect = play_text.get_rect(center=self.play_button.center)
            self.screen.blit(play_text, play_rect)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.play_button.collidepoint(mouse):
                        return "play"

            pygame.display.update()