import pygame

from settings import WHITE, CYAN, GREEN, RED, BLACK


def draw_hud(screen, player, font):
    text = (
        f"Камни: {player.stones}   "
        f"Бутылки: {player.bottles}   "
        f"Селёдки: {player.herrings}"
    )

    surface = font.render(text, True, WHITE)
    screen.blit(surface, (15, 15))

    help_text = (
        "E — эхо   1 — камень   "
        "2 — бутылка   3 — селёдка"
    )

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
        "2 — бросить бутылку",
        "3 — использовать селёдку",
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
