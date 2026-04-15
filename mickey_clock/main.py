import pygame
import sys
import math
from clock import get_time

pygame.init()

WIDTH = HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# загрузка без искажения
bg = pygame.image.load("images/clock.png").convert()
bg_rect = bg.get_rect()

scale = min(WIDTH / bg_rect.width, HEIGHT / bg_rect.height)
bg = pygame.transform.scale(bg, (int(bg_rect.width * scale), int(bg_rect.height * scale)))
bg_rect = bg.get_rect(center=(WIDTH // 2, HEIGHT // 2))

center = bg_rect.center

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    minutes, seconds = get_time()

    sec_angle = math.radians(seconds * 6 - 90)
    min_angle = math.radians(minutes * 6 - 90)

    sec_length = 140
    min_length = 115

    sec_x = center[0] + sec_length * math.cos(sec_angle)
    sec_y = center[1] + sec_length * math.sin(sec_angle)

    min_x = center[0] + min_length * math.cos(min_angle)
    min_y = center[1] + min_length * math.sin(min_angle)

    screen.fill((255, 255, 255))
    screen.blit(bg, bg_rect)

    pygame.draw.line(screen, (255, 0, 0), center, (sec_x, sec_y), 2)
    pygame.draw.line(screen, (0, 0, 0), center, (min_x, min_y), 5)

    pygame.display.flip()
    clock.tick(60)