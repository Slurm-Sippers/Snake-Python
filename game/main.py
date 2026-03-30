import pygame

pygame.init()

# Screen Configuration
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400
screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors to reference
WHITE = (200,200,200)
BLACK = (0,0,0)

# Font setup
font = pygame.font.Font(None,36)

def main():

    running = True
    current_direction = "RIGHT"

    while running:
        screen.fill((BLACK))
        draw_grid()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()

        if keys[pygame.K_w] and current_direction != "DOWN":
            current_direction = "UP"

        if keys[pygame.K_s] and current_direction != "UP":
            current_direction = "DOWN"

        if keys[pygame.K_a] and current_direction != "RIGHT":
            current_direction = "LEFT"

        if keys[pygame.K_d] and current_direction != "LEFT":
            current_direction = "RIGHT"

        pygame.display.flip()

# Grid Configuration
    # Top-left cell (0,0) 
    # Bottom-left cell (0,19)
    # Top-right cell (29,0)
    # Bottom-right cell (29,19)
def draw_grid():
    CELL_SIZE = 20
    for x in range(0,SCREEN_WIDTH,CELL_SIZE):
        for y in range(0,SCREEN_HEIGHT,CELL_SIZE):
            rect = pygame.Rect(x,y,CELL_SIZE,CELL_SIZE)
            pygame.draw.rect(screen,WHITE,rect,1)


if __name__ == "__main__":
    main()