import pygame
import sys
from player import MusicPlayer

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Music Player")

font = pygame.font.SysFont(None, 36)
clock = pygame.time.Clock()

# ⚠️ ВАЖНО: mp3 файлы
playlist = [
    "music/track1.mp3",
    "music/track2.mp3"
]

player = MusicPlayer(playlist)

running = True
while running:
    screen.fill((30, 30, 30))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:
                player.play()

            elif event.key == pygame.K_s:
                player.stop()

            elif event.key == pygame.K_n:
                player.next()

            elif event.key == pygame.K_b:
                player.previous()

            elif event.key == pygame.K_q:
                running = False

    # отображение трека
    text = font.render(
        f"Now Playing: {player.get_current_track()}",
        True,
        (255, 255, 255)
    )

    screen.blit(text, (50, 150))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()