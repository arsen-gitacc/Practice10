import pygame
import random

def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    clock = pygame.time.Clock()
    
    radius = 15
    x = 0
    y = 0
    mode = 'blue'
    tool = 'line' # Текущий инструмент: 'line', 'rect', 'circle', 'eraser'
    points = []
    
    print("Управление:")
    print("R, G, B - Смена цвета (Красный, Зеленый, Синий)")
    print("L - Рисование линией (по умолчанию)")
    print("C - Рисование кругами")
    print("S - Рисование прямоугольниками (Square)")
    print("E - Ластик (Eraser)")
    print("ЛКМ - Увеличить размер / ПКМ - Уменьшить размер")

    while True:
        pressed = pygame.key.get_pressed()
        alt_held = pressed[pygame.K_LALT] or pressed[pygame.K_RALT]
        ctrl_held = pressed[pygame.K_LCTRL] or pressed[pygame.K_RCTRL]
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
            if event.type == pygame.KEYDOWN:
                # Закрытие программно
                if event.key == pygame.K_w and ctrl_held:
                    return
                if event.key == pygame.K_F4 and alt_held:
                    return
                if event.key == pygame.K_ESCAPE:
                    return
            
                # ВЫБОР ЦВЕТА
                if event.key == pygame.K_r:
                    mode = 'red'
                elif event.key == pygame.K_g:
                    mode = 'green'
                elif event.key == pygame.K_b:
                    mode = 'blue'
                
                # ВЫБОР ИНСТРУМЕНТА
                elif event.key == pygame.K_l:
                    tool = 'line'
                elif event.key == pygame.K_c:
                    tool = 'circle'
                elif event.key == pygame.K_s:
                    tool = 'rect'
                elif event.key == pygame.K_e:
                    tool = 'eraser'

            # ИЗМЕНЕНИЕ РАЗМЕРА (Радиуса)
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: # Левый клик
                    radius = min(200, radius + 1)
                elif event.button == 3: # Правый клик
                    radius = max(1, radius - 1)
            
            if event.type == pygame.MOUSEMOTION:
                # Если мышь движется, сохраняем точку, цвет, радиус и тип инструмента
                position = event.pos
                points.append({
                    'pos': position,
                    'radius': radius,
                    'mode': mode,
                    'tool': tool
                })
                points = points[-512:] # Увеличил историю точек для плавности
                
        screen.fill((0, 0, 0))
        
        # Отрисовка всех объектов из истории
        for i in range(len(points)):
            item = points[i]
            curr_pos = item['pos']
            curr_radius = item['radius']
            curr_mode = item['mode']
            curr_tool = item['tool']
            
            # Определяем цвет
            color = get_color(curr_mode, i, len(points))
            
            if curr_tool == 'line':
                # Рисуем линию (соединяем с предыдущей точкой для плавности)
                if i > 0:
                    pygame.draw.line(screen, color, points[i-1]['pos'], curr_pos, curr_radius * 2)
            elif curr_tool == 'circle':
                pygame.draw.circle(screen, color, curr_pos, curr_radius)
            elif curr_tool == 'rect':
                # Рисуем квадрат из центра
                pygame.draw.rect(screen, color, (curr_pos[0] - curr_radius, curr_pos[1] - curr_radius, curr_radius*2, curr_radius*2))
            elif curr_tool == 'eraser':
                # Ластик — это просто рисование черным цветом (цветом фона)
                pygame.draw.circle(screen, (0, 0, 0), curr_pos, curr_radius)
        
        pygame.display.flip()
        clock.tick(60)

def get_color(mode, index, total):
    """Вспомогательная функция для расчета градиента цвета"""
    # Эффект затухания на основе индекса
    intensity = int(255 * (index / total))
    if mode == 'blue':
        return (0, 0, intensity)
    elif mode == 'red':
        return (intensity, 0, 0)
    elif mode == 'green':
        return (0, intensity, 0)
    return (255, 255, 255)

if __name__ == '__main__':
    main()