import pygame
import random
import sys

# -------------------
# Setup
# -------------------
pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dodge the Squares")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# -------------------
# Player
# -------------------
player = pygame.Rect(WIDTH // 2 - 20, HEIGHT - 50, 40, 40)
player_speed = 6

# -------------------
# Enemies
# -------------------
enemy_size = 30
enemy_speed = 4
enemies = []

# -------------------
# Game variables
# -------------------
score = 0
running = True


def spawn_enemy():
    x = random.randint(0, WIDTH - enemy_size)
    return pygame.Rect(x, 0, enemy_size, enemy_size)


# -------------------
# Game Loop
# -------------------
while running:
    clock.tick(60)
    score += 1

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x -= player_speed
    if keys[pygame.K_RIGHT]:
        player.x += player_speed

    player.x = max(0, min(WIDTH - player.width, player.x))

    # Spawn enemies randomly
    if random.randint(1, 30) == 1:
        enemies.append(spawn_enemy())

    # Move enemies
    for enemy in enemies:
        enemy.y += enemy_speed

    # Collision detection
    for enemy in enemies:
        if player.colliderect(enemy):
            running = False

    # Remove off-screen enemies
    enemies = [e for e in enemies if e.y < HEIGHT]

    # Drawing
    screen.fill((20, 20, 30))

    pygame.draw.rect(screen, (0, 200, 255), player)

    for enemy in enemies:
        pygame.draw.rect(screen, (255, 80, 80), enemy)

    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

pygame.quit()
print("Final Score:", score)
