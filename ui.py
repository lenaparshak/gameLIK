import pygame

from settings import WHITE, CYAN, GREEN, RED, BLACK

def draw_hud(screen, player, font):
    text = f"Камни: {player.stones}"

    surface = font.render(text, True, WHITE)
    screen.blit(surface, (15, 15))

    help_text = "E — эхо   1 — камень"

    help_surface = font.render(help_text, True, (180, 180, 190))
    screen.blit(help_surface, (15, 45))

def draw_menu(screen, big_font, font):
    screen.fill(BLACK)

    title = big_font.render("ТЁМНЫЙ РАЙОН: ЭХО", True, CYAN)
    subtitle = font.render(
        "Дойди от точки A до точки B",
        True,
        WHITE
    )
    controls = [
        "WASD или стрелки — движение",
        "E — эхолокация",
        "1 — бросить камень",
        "Нажми ENTER, чтобы начать"
    ]
    screen.blit(
        title,
        (screen.get_width() // 2 - title.get_width() // 2, 120)
    )

    screen.blit(
        subtitle,
        (screen.get_width() // 2 - subtitle.get_width() // 2, 190)
    )

    y = 260

    for line in controls:
        text = font.render(line, True, (180, 180, 190))
        screen.blit(
            text,
            (screen.get_width() // 2 - text.get_width() // 2, y)
        )
        y += 35
        
    authors_text = font.render(
        "Паршакова Елена | Кобзуненко Ирина | Ярушина Екатерина",
        True,
        CYAN 
    )
    screen.blit(
        authors_text,
        (
            screen.get_width() // 2 - authors_text.get_width() // 2,
            screen.get_height() - 40
        )
    )
def draw_end(screen, big_font, font, win):
    overlay = pygame.Surface(screen.get_size())
    overlay.set_alpha(190)
    overlay.fill(BLACK)
    screen.blit(overlay, (0, 0))

    if win:
        message = "ВЫ ВЫБРАЛИСЬ!"
        color = GREEN
    else:
        message = "ВАС ПОЙМАЛИ"
        color = RED

    text = big_font.render(message, True, color)
    hint = font.render(
        "Нажми R, чтобы начать заново",
        True,
        WHITE
    )
    screen.blit(
        text,
        (
            screen.get_width() // 2 - text.get_width() // 2,
            screen.get_height() // 2 - 60
        )
    )

    screen.blit(
        hint,
        (
            screen.get_width() // 2 - hint.get_width() // 2,
            screen.get_height() // 2 + 20
        )
    )
