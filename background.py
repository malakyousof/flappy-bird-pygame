import pygame

class Background:
    def __init__(self, screen_width, screen_height):
        self.width = screen_width
        self.height = screen_height

        self.layers = []
        self.x_positions = []
        self.speeds = [0.5, 0.5, 1, 1, 1.5, 1.5, 2, 3]

        for i in range(1, 9):
            layer = pygame.image.load(f"E:\\games and stuff\\flappy bird\\assets\\{i}.png").convert_alpha()
            layer = pygame.transform.scale(layer, (self.width, self.height))
            self.layers.append(layer)
            self.x_positions.append(0)

    def update(self):
        for i in range(len(self.layers)):
            self.x_positions[i] -= self.speeds[i]
            if self.x_positions[i] <= -self.width:
                self.x_positions[i] = 0

    def draw(self, screen):
        for i, layer in enumerate(self.layers):
            x = self.x_positions[i]
            screen.blit(layer, (x, 0))
            screen.blit(layer, (x + self.width, 0))