import pygame, sys
from pygame.locals import *
import random, time

pygame.init()

FPS = 60
FramePerSec = pygame.time.Clock()

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED   = (255, 0, 0)
YELLOW = (255, 255, 0)

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
SPEED = 5        
SCORE = 0        
COIN_COUNT = 0   

font_small = pygame.font.SysFont("Verdana", 20)
font_big = pygame.font.SysFont("Verdana", 60)
game_over_txt = font_big.render("Game Over", True, BLACK)

# Загрузка и масштабирование фона
try:
    background = pygame.image.load("racer/AnimatedStreet.png")
    background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))
except:
    background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    background.fill(WHITE)

DISPLAYSURF = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Car Racing Game")

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__() 
        self.image = pygame.image.load("racer/Enemy.png")
        # Принудительно уменьшаем врага до адекватных размеров
        self.image = pygame.transform.scale(self.image, (40, 80))
        self.rect = self.image.get_rect()
        self.rect.center = (random.randint(40, SCREEN_WIDTH-40), -200) # Еще выше!

    def move(self):
        global SCORE
        self.rect.move_ip(0, SPEED)
        if (self.rect.top > 600):
            SCORE += 1 
            self.rect.top = -200
            self.rect.center = (random.randint(40, SCREEN_WIDTH - 40), -200)

class Coin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        try:
            self.image = pygame.image.load("racer/Coin.png")
            self.image = pygame.transform.scale(self.image, (30, 30))
        except:
            self.image = pygame.Surface((30, 30))
            self.image.set_colorkey(BLACK)
            pygame.draw.circle(self.image, YELLOW, (15, 15), 15)
            
        self.rect = self.image.get_rect()
        self.rect.center = (random.randint(40, SCREEN_WIDTH-40), -500) # Монета еще дальше

    def move(self):
        self.rect.move_ip(0, SPEED)
        if (self.rect.top > 600):
            self.reset()

    def reset(self):
        self.rect.top = -500
        self.rect.center = (random.randint(40, SCREEN_WIDTH - 40), -500)

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__() 
        self.image = pygame.image.load("racer/Player.png")
        # Принудительно уменьшаем игрока
        self.image = pygame.transform.scale(self.image, (40, 80))
        self.rect = self.image.get_rect()
        self.rect.center = (200, 500) # Ставим игрока ровно по центру снизу
        
    def move(self):
        pressed_keys = pygame.key.get_pressed()
        if self.rect.left > 0:
            if pressed_keys[K_LEFT]:
                self.rect.move_ip(-5, 0)
        if self.rect.right < SCREEN_WIDTH:        
            if pressed_keys[K_RIGHT]:
                self.rect.move_ip(5, 0)

# Инициализация объектов
P1 = Player()
E1 = Enemy()
C1 = Coin()

enemies = pygame.sprite.Group()
enemies.add(E1)
coins = pygame.sprite.Group()
coins.add(C1)
all_sprites = pygame.sprite.Group()
all_sprites.add(P1)
all_sprites.add(E1)
all_sprites.add(C1)

INC_SPEED = pygame.USEREVENT + 1
pygame.time.set_timer(INC_SPEED, 1000)

while True:
    for event in pygame.event.get():
        if event.type == INC_SPEED:
            SPEED += 0.2 # Чуть помедленнее нарастание скорости
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    DISPLAYSURF.blit(background, (0,0))
    
    # Отрисовка текста
    scores = font_small.render("Score: " + str(SCORE), True, BLACK)
    coins_txt = font_small.render("Coins: " + str(COIN_COUNT), True, BLACK)
    DISPLAYSURF.blit(scores, (10, 10))
    DISPLAYSURF.blit(coins_txt, (SCREEN_WIDTH - 110, 10))

    for entity in all_sprites:
        DISPLAYSURF.blit(entity.image, entity.rect)
        entity.move()

    # Сбор монет
    if pygame.sprite.spritecollideany(P1, coins):
        COIN_COUNT += 1
        C1.reset()

    # Проверка столкновения
    if pygame.sprite.spritecollideany(P1, enemies):
        # Если столкнулись, даем шанс — проверяем еще раз через 1 кадр
        # Это исключит случайные баги при загрузке
        time.sleep(0.1)
        if pygame.sprite.spritecollideany(P1, enemies):
            try:
                pygame.mixer.Sound('racer/crash.wav').play()
            except:
                pass
            DISPLAYSURF.fill(RED)
            DISPLAYSURF.blit(game_over_txt, (30, 250))
            pygame.display.update()
            for entity in all_sprites:
                entity.kill() 
            time.sleep(2)
            pygame.quit()
            sys.exit()        
         
    pygame.display.update()
    FramePerSec.tick(FPS)