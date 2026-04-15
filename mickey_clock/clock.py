# import pygame
# import datetime
# import math

# class MickeyClock:
#     def __init__(self, screen, center):
#         self.screen = screen

#         # загружаем картинку
#         self.bg = pygame.image.load("images/mickeyclock.png").convert_alpha()

#         # центрируем картинку
#         self.rect = self.bg.get_rect(center=center)

#     def draw(self):
#         # рисуем фон
#         self.screen.blit(self.bg, self.rect)

#         # центр картинки (ВАЖНО!)
#         center = self.rect.center

#         # текущее время
#         now = datetime.datetime.now()
#         minutes = now.minute
#         seconds = now.second

#         # углы
#         min_angle = minutes * 6
#         sec_angle = seconds * 6

#         # длина стрелок
#         min_len = 120
#         sec_len = 150

#         # минутная стрелка
#         min_x = center[0] + min_len * math.cos(math.radians(min_angle - 90))
#         min_y = center[1] + min_len * math.sin(math.radians(min_angle - 90))

#         # секундная стрелка
#         sec_x = center[0] + sec_len * math.cos(math.radians(sec_angle - 90))
#         sec_y = center[1] + sec_len * math.sin(math.radians(sec_angle - 90))

#         # рисуем
#         pygame.draw.line(self.screen, (0, 0, 0), center, (min_x, min_y), 6)
#         pygame.draw.line(self.screen, (255, 0, 0), center, (sec_x, sec_y), 3)
import datetime

def get_time():
    now = datetime.datetime.now()
    minutes = now.minute
    seconds = now.second
    return minutes, seconds