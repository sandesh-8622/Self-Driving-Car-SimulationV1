import pygame
import sys

WIDTH, HEIGHT = 1280, 720
MAP_FILE = "map.png"

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Self Driving Car")
clock = pygame.time.Clock()
game_map = pygame.transform.scale(
    pygame.image.load(MAP_FILE).convert(), (WIDTH, HEIGHT))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    screen.blit(game_map, (0, 0))
    pygame.display.flip()
    clock.tick(60)
