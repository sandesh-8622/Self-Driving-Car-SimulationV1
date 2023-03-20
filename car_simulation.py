import pygame
import sys
import math

WIDTH, HEIGHT = 1280, 720
CAR_SIZE_X, CAR_SIZE_Y = 40, 60
BORDER_COLOR = (255, 255, 255)
SPEED = 5
MAP_FILE = "map.png"

class Car:
    def __init__(self):
        self.sprite = pygame.image.load("car.png").convert_alpha()
        self.sprite = pygame.transform.scale(self.sprite, (CAR_SIZE_X, CAR_SIZE_Y))
        self.rotated_sprite = self.sprite
        self.position = [400.0, 625.0]
        self.angle = 0.0
        self.center = [self.position[0] + CAR_SIZE_X / 2,
                       self.position[1] + CAR_SIZE_Y / 2]
        self.alive = True

    def draw(self, screen):
        screen.blit(self.rotated_sprite, self.position)

    def check_collision(self, game_map):
        self.alive = True
        for point in self.corners:
            x, y = int(point[0]), int(point[1])
            if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
                self.alive = False
                return
            if game_map.get_at((x, y)) == BORDER_COLOR:
                self.alive = False
                return

    def update(self, game_map):
        self.rotated_sprite = pygame.transform.rotate(self.sprite, self.angle)
        self.position[0] += math.cos(math.radians(360 - self.angle)) * SPEED
        self.position[1] += math.sin(math.radians(360 - self.angle)) * SPEED
        self.center = [int(self.position[0]) + CAR_SIZE_X / 2,
                       int(self.position[1]) + CAR_SIZE_Y / 2]
        length = 0.5 * CAR_SIZE_X
        self.corners = [
            [self.center[0] + math.cos(math.radians(360 - (self.angle + 30))) * length,
             self.center[1] + math.sin(math.radians(360 - (self.angle + 30))) * length],
            [self.center[0] + math.cos(math.radians(360 - (self.angle - 30))) * length,
             self.center[1] + math.sin(math.radians(360 - (self.angle - 30))) * length],
            [self.center[0] + math.cos(math.radians(360 - (self.angle + 150))) * length,
             self.center[1] + math.sin(math.radians(360 - (self.angle + 150))) * length],
            [self.center[0] + math.cos(math.radians(360 - (self.angle - 150))) * length,
             self.center[1] + math.sin(math.radians(360 - (self.angle - 150))) * length],
        ]
        self.check_collision(game_map)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
game_map = pygame.transform.scale(
    pygame.image.load(MAP_FILE).convert(), (WIDTH, HEIGHT))
car = Car()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    if not car.alive:
        car = Car()
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        car.angle += 5
    if keys[pygame.K_RIGHT]:
        car.angle -= 5
    car.update(game_map)
    screen.blit(game_map, (0, 0))
    car.draw(screen)
    pygame.display.flip()
    clock.tick(60)
