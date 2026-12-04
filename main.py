
import pygame
import random
import sys

# Mengaktifkan pygame
pygame.init()

# Ukuran layar
WIDTH = 600
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird - Python")

clock = pygame.time.Clock()

# Warna
SKY = (80, 190, 220)
GREEN = (80, 190, 70)
DARK_GREEN = (30, 130, 40)
YELLOW = (255, 220, 50)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Font
font = pygame.font.SysFont("Arial", 35)
small_font = pygame.font.SysFont("Arial", 24)

# Pengaturan burung
bird_x = 100
bird_y = 300
bird_size = 35
gravity = 0.45
velocity = 0

# Pengaturan pipa
pipe_width = 75
pipe_gap = 190
pipe_speed = 3
pipes = []

# Skor
score = 0
game_over = False

# Waktu pembuatan pipa
last_pipe = pygame.time.get_ticks()


# Membuat pipa
def create_pipe():
    gap_y = random.randint(220, 480)

    return {
        "x": WIDTH,
        "gap_y": gap_y,
        "passed": False
    }


# Mengulang permainan
def reset_game():
    global bird_y, velocity, pipes
    global score, game_over, last_pipe

    bird_y = 300
    velocity = 0
    pipes = []
    score = 0
    game_over = False

    last_pipe = pygame.time.get_ticks()


# Game utama
running = True

while running:

    clock.tick(60)

    # Mengambil input keyboard
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE and not game_over:
                velocity = -8

            if event.key == pygame.K_r and game_over:
                reset_game()

    # Background
    screen.fill(SKY)

    # Tanah
    pygame.draw.rect(
        screen, GREEN,
        (0, 620, WIDTH, 80)
    )

    pygame.draw.rect(
        screen, DARK_GREEN,
        (0, 620, WIDTH, 8)
    )

    # Burung
    bird_rect = pygame.Rect(
        bird_x, int(bird_y),
        bird_size, bird_size
    )

    pygame.draw.ellipse(
        screen, YELLOW, bird_rect
    )

    pygame.draw.circle(
        screen, WHITE,
        (bird_x + 25, int(bird_y) + 10), 7
    )

    pygame.draw.circle(
        screen, BLACK,
        (bird_x + 28, int(bird_y) + 10), 3
    )

    # Jika permainan belum berakhir
    if not game_over:

        # Gravitasi
        velocity += gravity
        bird_y += velocity

        # Membuat pipa baru
        current_time = pygame.time.get_ticks()

        if current_time - last_pipe > 1500:
            pipes.append(create_pipe())
            last_pipe = current_time

        # Menggerakkan pipa
        for pipe in pipes:

            pipe["x"] -= pipe_speed

            x = int(pipe["x"])
            gap = pipe["gap_y"]

            top_pipe = pygame.Rect(
                x, 0,
                pipe_width,
                gap - pipe_gap // 2
            )

            bottom_pipe = pygame.Rect(
                x, gap + pipe_gap // 2,
                pipe_width,
                620 - (gap + pipe_gap // 2)
            )

            # Menggambar pipa
            pygame.draw.rect(
                screen, GREEN, top_pipe
            )

            pygame.draw.rect(
                screen, GREEN, bottom_pipe
            )

            pygame.draw.rect(
                screen, DARK_GREEN, top_pipe,
                5
            )

            pygame.draw.rect(
                screen, DARK_GREEN, bottom_pipe,
                5
            )

            # Mengecek tabrakannnnnnnnnn
            if bird_rect.colliderect(top_pipe):
                game_over = True

            if bird_rect.colliderect(bottom_pipe):
                game_over = True

            # Menambah skor
            if not pipe["passed"] and x + pipe_width < bird_x:
                score += 1
                pipe["passed"] = True

        # Menghapus pipa yang sudah lewat
        pipes = [
            pipe for pipe in pipes
            if pipe["x"] > -pipe_width
        ]

        # Mengecek tabrakan dengan tanah dan batas atas
        if bird_y < 0 or bird_y + bird_size > 620:
            game_over = True

    # Menampilkan skor
    score_text = font.render(
        "Score: " + str(score),
        True, WHITE
    )

    screen.blit(score_text, (20, 20))

    # Tampilan Game Overrrrrrrrr
    if game_over:

        over_text = font.render(
            "GAME OVER",
            True, WHITE
        )

        restart_text = small_font.render(
            "Tekan R untuk bermain lagi",
            True, WHITE
        )

        screen.blit(
            over_text,
            (WIDTH // 2 - 110, 280)
        )

        screen.blit(
            restart_text,
            (WIDTH // 2 - 145, 330)
        )

    pygame.display.update()

pygame.quit()
sys.exit()
