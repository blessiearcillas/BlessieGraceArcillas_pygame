import pygame, random, sys

# --- setup ---
pygame.init()
WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Neon Drift")
CLOCK = pygame.time.Clock()
FONT = pygame.font.SysFont("Segoe UI", 24)

# --- colors ---
BLACK = (10, 10, 20)
NEON_BLUE = (0, 200, 255)
NEON_PINK = (255, 50, 150)
WHITE = (240, 240, 240)

# --- classes ---
class Player:
    def __init__(self):
        self.width, self.height = 40, 60
        self.x = WIDTH // 2 - self.width // 2
        self.y = HEIGHT - self.height - 20
        self.speed = 8

    def move(self, keys):
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed
        self.x = max(100, min(self.x, WIDTH - 100 - self.width))  # keep on road

    def draw(self):
        pygame.draw.rect(SCREEN, NEON_PINK, (self.x, self.y, self.width, self.height), border_radius=8)


class Obstacle:
    def __init__(self):
        self.width, self.height = 40, 60
        self.x = random.choice([160, 260, 360, 460, 560])  # lanes
        self.y = -self.height
        self.speed = random.randint(5, 9)

    def update(self):
        self.y += self.speed

    def draw(self):
        pygame.draw.rect(SCREEN, NEON_BLUE, (self.x, self.y, self.width, self.height), border_radius=6)


# --- game loop ---
def game():
    player = Player()
    obstacles = []
    score = 0
    frame = 0
    running = True
    game_over = False

    while running:
        CLOCK.tick(60)
        SCREEN.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if game_over and event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                return game()  # restart

        keys = pygame.key.get_pressed()
        if not game_over:
            player.move(keys)

        # road lines animation
        for i in range(0, HEIGHT, 80):
            pygame.draw.rect(SCREEN, WHITE, (WIDTH//2 - 5, (i + frame*10) % HEIGHT, 10, 40))
        frame += 1

        # spawn obstacles
        if not game_over and frame % 40 == 0:
            obstacles.append(Obstacle())

        # update + draw obstacles
        if not game_over:
            for ob in obstacles:
                ob.update()
        for ob in obstacles:
            ob.draw()

        # draw player
        player.draw()

        # collision check
        if not game_over:
            for ob in obstacles:
                rect_player = pygame.Rect(player.x, player.y, player.width, player.height)
                rect_ob = pygame.Rect(ob.x, ob.y, ob.width, ob.height)
                if rect_player.colliderect(rect_ob):
                    game_over = True

        # update score
        if not game_over:
            score += 1
        score_text = FONT.render(f"Score: {score}", True, WHITE)
        SCREEN.blit(score_text, (20, 20))

        # game over screen
        if game_over:
            over = FONT.render("GAME OVER! Press R to Restart", True, WHITE)
            SCREEN.blit(over, (WIDTH//2 - over.get_width()//2, HEIGHT//2))

        pygame.display.flip()


if __name__ == "__main__":
    game()
