import pygame
import random
import time

# Инициализация Pygame
pygame.init()

# Настройки экрана
WIDTH, HEIGHT = 600, 400
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game: Levels & Speed")

# Цвета
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
BLACK = (0, 0, 0)
RED = (213, 50, 80)
GREEN = (0, 255, 0)
BLUE = (50, 153, 213)

# Параметры змеи
SNAKE_BLOCK = 20  # Размер одного сегмента змеи
snake_speed = 10  # Начальная скорость

# Шрифты
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)

def display_score(score, level):
    """Функция для отображения счета и уровня на экране"""
    value = score_font.render("Score: " + str(score) + "  Level: " + str(level), True, YELLOW)
    SCREEN.blit(value, [10, 10])

def draw_snake(snake_block, snake_list):
    """Рисуем каждый сегмент змейки"""
    for x in snake_list:
        pygame.draw.rect(SCREEN, GREEN, [x[0], x[1], snake_block, snake_block])

def message(msg, color):
    """Вывод сообщений в центре экрана"""
    mesg = font_style.render(msg, True, color)
    SCREEN.blit(mesg, [WIDTH / 6, HEIGHT / 3])

def gameLoop():
    game_over = False
    game_close = False

    # Начальные координаты змеи (центр экрана)
    x1 = WIDTH / 2
    y1 = HEIGHT / 2

    # Изменение координат
    x1_change = 0
    y1_change = 0

    snake_list = []
    length_of_snake = 1
    
    score = 0
    level = 1
    current_speed = 10

    # Генерируем первую еду
    foodx = round(random.randrange(0, WIDTH - SNAKE_BLOCK) / 20.0) * 20.0
    foody = round(random.randrange(0, HEIGHT - SNAKE_BLOCK) / 20.0) * 20.0

    clock = pygame.time.Clock()

    while not game_over:

        while game_close == True:
            SCREEN.fill(BLUE)
            message("Game Over! Q-Выход или C-Играть снова", RED)
            display_score(score, level)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        gameLoop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x1_change == 0:
                    x1_change = -SNAKE_BLOCK
                    y1_change = 0
                elif event.key == pygame.K_RIGHT and x1_change == 0:
                    x1_change = SNAKE_BLOCK
                    y1_change = 0
                elif event.key == pygame.K_UP and y1_change == 0:
                    y1_change = -SNAKE_BLOCK
                    x1_change = 0
                elif event.key == pygame.K_DOWN and y1_change == 0:
                    y1_change = SNAKE_BLOCK
                    x1_change = 0

        # ПРОВЕРКА НА СТОЛКНОВЕНИЕ С ГРАНИЦЕЙ
        if x1 >= WIDTH or x1 < 0 or y1 >= HEIGHT or y1 < 0:
            game_close = True
        
        x1 += x1_change
        y1 += y1_change
        SCREEN.fill(BLACK)
        
        # Рисуем еду
        pygame.draw.rect(SCREEN, RED, [foodx, foody, SNAKE_BLOCK, SNAKE_BLOCK])
        
        snake_head = []
        snake_head.append(x1)
        snake_head.append(y1)
        snake_list.append(snake_head)
        
        if len(snake_list) > length_of_snake:
            del snake_list[0]

        # ПРОВЕРКА НА СТОЛКНОВЕНИЕ С САМИМ СОБОЙ
        for x in snake_list[:-1]:
            if x == snake_head:
                game_close = True

        draw_snake(SNAKE_BLOCK, snake_list)
        display_score(score, level)

        pygame.display.update()

        # ЕСЛИ ЗМЕЯ СЪЕЛА ЕДУ
        if x1 == foodx and y1 == foody:
            # Генерация новой позиции еды, чтобы она не попала на змею
            food_on_snake = True
            while food_on_snake:
                foodx = round(random.randrange(0, WIDTH - SNAKE_BLOCK) / 20.0) * 20.0
                foody = round(random.randrange(0, HEIGHT - SNAKE_BLOCK) / 20.0) * 20.0
                food_on_snake = any(segment == [foodx, foody] for segment in snake_list)
            
            length_of_snake += 1
            score += 1
            
            # ДОБАВЛЕНИЕ УРОВНЕЙ: Каждые 3 очка новый уровень
            if score % 3 == 0:
                level += 1
                current_speed += 3 # УВЕЛИЧЕНИЕ СКОРОСТИ

        clock.tick(current_speed)

    pygame.quit()
    quit()

gameLoop()