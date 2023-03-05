import pygame
import sys
import math

WIDTH, HEIGHT = 1280, 720
CAR_SIZE_X, CAR_SIZE_Y = 40, 60
MAP_FILE = "map.png"

class Car:
    def __init__(self):
        self.sprite = pygame.image.load("car.png").convert_alpha()
        self.sprite = pygame.transform.scale(self.sprite, (CAR_SIZE_X, CAR_SIZE_Y))
        self.rotated_sprite = self.sprite
        self.position = [400.0, 625.0]
        self.angle = 0.0
        self.alive = True

    def draw(self, screen):
        screen.blit(self.rotated_sprite, self.position)

    def update(self):
        self.rotated_sprite = pygame.transform.rotate(self.sprite, self.angle)
        self.position[0] += math.cos(math.radians(360 - self.angle)) * 5
        self.position[1] += math.sin(math.radians(360 - self.angle)) * 5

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
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        car.angle += 5
    if keys[pygame.K_RIGHT]:
        car.angle -= 5
    car.update()
    screen.blit(game_map, (0, 0))
    car.draw(screen)
    pygame.display.flip()
    clock.tick(60)
