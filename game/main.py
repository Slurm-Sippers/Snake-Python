import pygame
import random
import pygame_menu
from pygame_menu import themes

pygame.init()

# Screen Configuration
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400
CELL_SIZE = 20

GRID_WIDTH = SCREEN_WIDTH // CELL_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // CELL_SIZE

screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors to reference
WHITE = (200,200,200)
BLACK = (0,0,0)
GREEN = (0,255,0)
RED = (255,0,0)

# Theme Setup
my_theme = pygame_menu.Theme()
my_theme.background_color = BLACK
my_theme.title_background_color = BLACK
my_theme.title_font = "font.ttf"
my_theme.title_font_size = 100
my_theme.title_font_color = GREEN
my_theme.widget_font = "font.ttf"
my_theme.widget_font_size = 40
my_theme.widget_font_color = WHITE
my_theme.selection_color = GREEN
my_theme.widget_alignment = pygame_menu.locals.ALIGN_CENTER

### Input ###

def handle_input(keys, direction):
    if keys[pygame.K_w] and direction != (0, 1):
        direction = (0, -1)

    elif keys[pygame.K_s] and direction != (0, -1):
        direction = (0, 1)

    elif keys[pygame.K_a] and direction != (1, 0):
        direction = (-1, 0)

    elif keys[pygame.K_d] and direction != (-1, 0):
        direction = (1, 0)
    
    return direction

### Game Logic ###

def update_snake(body_pos, direction,food_pos):
    head = body_pos[-1]
    new_head = (head[0] + direction[0], head[1] + direction[1])

    if (new_head in body_pos or 
        new_head[0] <0 or new_head[0] >= GRID_WIDTH or 
        new_head[1] <0 or new_head[1] >= GRID_HEIGHT):
        return True,body_pos

    body_pos.append(new_head)
    
    if new_head == food_pos:
        return False,body_pos
    else:
        body_pos.pop(0)
        return False,body_pos

def calc_food_pos(body_pos):
    while True:
        x = random.randrange(0,SCREEN_WIDTH//CELL_SIZE)
        y = random.randrange(0,SCREEN_HEIGHT//CELL_SIZE)
        
        if (x,y) not in body_pos:
            return (x,y)

### Drawing ###

def draw_grid():
    for x in range(0,SCREEN_WIDTH,CELL_SIZE):
        for y in range(0,SCREEN_HEIGHT,CELL_SIZE):
            rect = pygame.Rect(x,y,CELL_SIZE,CELL_SIZE)
            pygame.draw.rect(screen,WHITE,rect,1)
    
def draw_snake(body_pos):
    for (x,y) in body_pos:
        rect = pygame.Rect(x*CELL_SIZE,y*CELL_SIZE,CELL_SIZE,CELL_SIZE)
        pygame.draw.rect(screen,GREEN,rect,0)

def draw_food(food_pos):
    center_x = food_pos[0] * CELL_SIZE + CELL_SIZE // 2
    center_y = food_pos[1] * CELL_SIZE + CELL_SIZE // 2
    radius = CELL_SIZE // 2

    pygame.draw.circle(screen,RED,(center_x,center_y),radius)

def start_game():
    running = True
    game_over_flag = False
    clock = pygame.time.Clock()

    direction = (1, 0)
    body_pos = [(0,0), (1,0), (2,0), (3,0), (4,0), (5,0), (6,0), (7,0), (8,0), (9,0)]
    food_pos = calc_food_pos(body_pos)

    while running:
        screen.fill(BLACK)
        # draw_grid()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        direction = handle_input(keys,direction)

        game_over_flag,body_pos = update_snake(body_pos,direction,food_pos)

        if game_over_flag == True:
            running = end_game(score=0)
        elif food_pos == body_pos[-1]:
            food_pos = calc_food_pos(body_pos)

        draw_snake(body_pos)
        draw_food(food_pos)
        clock.tick(10)

        pygame.display.flip()

def main():
    mainmenu = pygame_menu.Menu('Snake Game',SCREEN_WIDTH,SCREEN_HEIGHT,theme=my_theme)
    mainmenu.add.button('Play',start_game)
    mainmenu.add.button('Quit',pygame_menu.events.EXIT)
    
    mainmenu.mainloop(screen)

def end_game(score = 0):
    return False

if __name__ == "__main__":
    main()