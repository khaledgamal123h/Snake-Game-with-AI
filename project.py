import pygame
import random
import sys
from collections import deque  # لاستعمال خوارزمية BFS

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
TILE_SIZE = 25

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Initialize screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game with BFS and AI Control")

# Clock for controlling frame rate
clock = pygame.time.Clock()

# Snake and food initialization
snake = [(100, 50), (75, 50), (50, 50)]
snake_dir = "RIGHT"
food = (random.randrange(0, WIDTH, TILE_SIZE), random.randrange(0, HEIGHT, TILE_SIZE))
score = 0
ai_enabled = True

# Directions for BFS
directions = {
    "UP": (0, -TILE_SIZE),
    "DOWN": (0, TILE_SIZE),
    "LEFT": (-TILE_SIZE, 0),
    "RIGHT": (TILE_SIZE, 0),
}


# Function to draw the snake
def draw_snake(snake):
    for segment in snake:
        pygame.draw.rect(
            screen, GREEN, pygame.Rect(segment[0], segment[1], TILE_SIZE, TILE_SIZE)
        )


# Function to draw the food
def draw_food(food):
    pygame.draw.rect(screen, RED, pygame.Rect(food[0], food[1], TILE_SIZE, TILE_SIZE))


# Check collision
def check_collision(snake):
    head = snake[0]
    if head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT:
        return True
    if head in snake[1:]:
        return True
    return False


# Spawn new food
def spawn_food(snake):
    while True:
        food = (
            random.randrange(0, WIDTH, TILE_SIZE),
            random.randrange(0, HEIGHT, TILE_SIZE),
        )
        if food not in snake:
            return food


# BFS algorithm to find the shortest path to food
def bfs(snake, food):
    start = snake[0]
    queue = deque([(start, [])])
    visited = set()
    visited.add(start)

    while queue:
        current, path = queue.popleft()

        if current == food:
            return path

        for direction, (dx, dy) in directions.items():
            next_pos = (current[0] + dx, current[1] + dy)

            if (
                0 <= next_pos[0] < WIDTH
                and 0 <= next_pos[1] < HEIGHT
                and next_pos not in snake
                and next_pos not in visited
            ):
                visited.add(next_pos)
                queue.append((next_pos, path + [direction]))

    return []


# Function to move the snake with wrap-around
def move_snake(snake, direction):
    x, y = snake[0]
    dx, dy = directions[direction]

    # Wrap-around logic: the snake will appear from the opposite edge if it hits the wall
    new_head = ((x + dx) % WIDTH, (y + dy) % HEIGHT)

    # Insert the new head at the front of the snake
    snake.insert(0, new_head)


# Game loop
running = True
while running:
    screen.fill(BLACK)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # استخدام BFS للعثور على أفضل حركة إذا كان AI مفعل
    if ai_enabled:
        path = bfs(snake, food)
        if path:
            snake_dir = path[0]

    # Move the snake with wrap-around
    move_snake(snake, snake_dir)

    # Check if snake eats the food
    if snake[0] == food:
        score += 1
        food = spawn_food(snake)
    else:
        snake.pop()  # إزالة الجزء الأخير من جسم الثعبان

    # Check collisions
    if check_collision(snake):
        font = pygame.font.Font(None, 50)
        text = font.render("Game Over! Score: " + str(score), True, WHITE)
        screen.blit(text, (WIDTH // 4, HEIGHT // 2))
        pygame.display.flip()
        pygame.time.wait(3000)
        running = False

    # Draw snake and food
    draw_snake(snake)
    draw_food(food)

    # Display score and AI status
    font = pygame.font.Font(None, 35)
    score_text = font.render(
        f"Score: {score} | AI: {'ON' if ai_enabled else 'OFF'}", True, WHITE
    )
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(10)

pygame.quit()
sys.exit()
