import pygame

class Bird:
    def __init__(self, x, y, image_path, sound_path=None, size=45, die_sound_path=None):
        self.x = x
        self.y = y
        self.velocity = 0
        self.base_gravity = 0.6
        self.max_gravity = 1.2
        self.gravity = self.base_gravity
        self.jump_strength = -8
        self.dead = False

        raw_image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(raw_image, (size, size))
        self.rect = self.image.get_rect(center=(self.x, self.y))

        self.jump_sound = None
        if sound_path:
            self.jump_sound = pygame.mixer.Sound(sound_path)
            self.jump_sound.set_volume(0.7)

        self.die_sound = None
        if die_sound_path:
            self.die_sound = pygame.mixer.Sound(die_sound_path)

    def jump(self):
        if not self.dead:
            self.velocity = self.jump_strength
            if self.jump_sound:
                self.jump_sound.play()

    def update(self, screen_height, score):
        if self.dead:
            return

        # gravity increases in steps of 10 score, capped once score hits 100
        milestone = min(score // 10, 10)          # 0 through 10
        step_size = (self.max_gravity - self.base_gravity) / 10
        self.gravity = self.base_gravity + milestone * step_size

        self.velocity += self.gravity
        self.y += self.velocity
        self.rect.centery = self.y

        if self.rect.top <= 0:
            self.rect.top = 0
            self.y = self.rect.centery
            self.dead = True
            if self.die_sound:
                self.die_sound.play()

        if self.rect.bottom >= screen_height:
            self.rect.bottom = screen_height
            self.y = self.rect.centery
            self.dead = True
            if self.die_sound:
                self.die_sound.play()

    def draw(self, screen):
        screen.blit(self.image, self.rect)