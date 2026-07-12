import pygame
import random

class Pipe:
    def __init__(self, x, gap_y, gap_size, base_image, screen_height, speed=3):
        self.x = x
        self.gap_y = gap_y
        self.gap_size = gap_size
        self.speed = speed
        self.passed = False

        pipe_width = base_image.get_width()
        top_height = gap_y - gap_size // 2
        bottom_height = screen_height - (gap_y + gap_size // 2)

        self.image_top = pygame.transform.scale(base_image, (pipe_width, max(top_height, 1)))

        flipped_base = pygame.transform.flip(base_image, False, True)
        self.image_bottom = pygame.transform.scale(flipped_base, (pipe_width, max(bottom_height, 1)))

        self.top_rect = self.image_top.get_rect(midtop=(x, 0))
        self.bottom_rect = self.image_bottom.get_rect(midbottom=(x, screen_height))

    def update(self):
        self.x -= self.speed
        self.top_rect.centerx = self.x
        self.bottom_rect.centerx = self.x

    def draw(self, screen):
        screen.blit(self.image_top, self.top_rect)
        screen.blit(self.image_bottom, self.bottom_rect)

    def draw_debug(self, screen):
        pygame.draw.rect(screen, (0, 255, 0), self.top_rect.inflate(-6, -6), 2)
        pygame.draw.rect(screen, (0, 255, 0), self.bottom_rect.inflate(-6, -6), 2)

    def off_screen(self):
        return self.x < -100

    def collides_with(self, bird_rect):
        top_hitbox = self.top_rect.inflate(-6, -6)
        bottom_hitbox = self.bottom_rect.inflate(-6, -6)
        bird_hitbox = bird_rect.inflate(-6, -6)
        return bird_hitbox.colliderect(top_hitbox) or bird_hitbox.colliderect(bottom_hitbox)


class PipeGen:
    def __init__(self, screen_width, screen_height, image_path, pipe_width=100):
        self.screen_width = screen_width
        self.screen_height = screen_height

        raw_image = pygame.image.load(image_path).convert_alpha()

        mask = pygame.mask.from_surface(raw_image)
        rects = mask.get_bounding_rects()
        if rects:
            bounds = rects[0]
            for r in rects[1:]:
                bounds = bounds.union(r)
            raw_image = raw_image.subsurface(bounds).copy()

        scale_factor = pipe_width / raw_image.get_width()
        base_height = int(raw_image.get_height() * scale_factor)
        self.base_image = pygame.transform.scale(raw_image, (pipe_width, base_height))

        self.pipes = []
        self.spawn_timer = 0

        self.pipe_speed = 3
        self.spawn_interval = 120
        self.min_spawn_interval = 60
        self.max_spawn_interval = 150

        self.gap_size = 180
        self.min_gap = 120
        self.max_gap = 260

        self.score = 0

        self.check_timer = 0
        self.check_interval = 2000
        self.last_score = 0

        self.point_sound = pygame.mixer.Sound("E:\\games and stuff\\flappy bird\\assets\\sfx_point.mp3")

    def spawn_pipe(self):
        gap_y = random.randint(150, self.screen_height - 150)
        pipe = Pipe(self.screen_width, gap_y, self.gap_size, self.base_image, self.screen_height, self.pipe_speed)
        self.pipes.append(pipe)

    def update(self, dt, bird):
        self.spawn_timer += 1
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_pipe()
            self.spawn_timer = 0

        for pipe in self.pipes:
            pipe.update()
            if not pipe.passed and pipe.x < bird.x:
                pipe.passed = True
                self.score += 1
                self.point_sound.play()

        self.pipes = [p for p in self.pipes if not p.off_screen()]

        self.check_timer += dt
        if self.check_timer >= self.check_interval:
            self.adjust_difficulty()
            self.check_timer = 0

    def adjust_difficulty(self):
        score_gain = self.score - self.last_score
        self.last_score = self.score

        if score_gain == 0:
            self.gap_size = min(self.gap_size + 20, self.max_gap)
            self.spawn_interval = min(self.spawn_interval + 10, self.max_spawn_interval)
        elif score_gain >= 2:
            self.gap_size = max(self.gap_size - 10, self.min_gap)
            self.spawn_interval = max(self.spawn_interval - 10, self.min_spawn_interval)

    def draw(self, screen):
        for pipe in self.pipes:
            pipe.draw(screen)

    def check_collision(self, bird_rect):
        return any(pipe.collides_with(bird_rect) for pipe in self.pipes)