import pygame

import settings
import colors
import player
import items
import engine
import map
import level1
import level2
import level3

pygame.init()

screen = pygame.display.set_mode(
(settings.WIDTH, settings.HEIGHT)
)

pygame.display.set_caption(settings.TITLE)
clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 28)
big_font = pygame.font.SysFont(None, 56)

current_level = level1
game = engine.Game(current_level)
effects = engine.Effects()

state = "menu"
running = True

while running:
  keys = pygame.key.get_pressed()

for event in pygame.event.get():
    if event.type == pygame.QUIT:
        running = False

    elif event.type == pygame.KEYDOWN:
        if event.key == pygame.K_ESCAPE:
            running = False

        elif state == "menu" and event.key == pygame.K_RETURN:
            state = "playing"

        elif state == "playing":
            if event.key == pygame.K_e and game.echo_cooldown <= 0:
                game.make_echo(settings.ECHO_RADIUS)
                effects.play("echo")
                effects.add_shake(4)

            elif event.key == pygame.K_1:
                game.throw_item(
                    "stone",
                    (game.player["x"] + 100, game.player["y"])
                )

            elif event.key == pygame.K_2:
                game.throw_item(
                    "bottle",
                    (game.player["x"] + 120, game.player["y"])
                )

            elif event.key == pygame.K_3:
                game.throw_item(
                    "herring",
                    (game.player["x"] + 140, game.player["y"])
                )

        elif state == "end" and event.key == pygame.K_r:
            current_level = level1
            game = engine.Game(current_level)
            state = "playing"

if state == "menu":
    screen.fill(colors.BLACK)
    title = big_font.render(
        settings.TITLE,
        True,
        colors.CYAN
    )

    hint = font.render(
        "Нажми ENTER, чтобы начать",
        True,
        colors.WHITE
    )

    screen.blit(
        title,
        (
            settings.WIDTH // 2 - title.get_width() // 2,
            settings.HEIGHT // 2 - 80
        )
    )

    screen.blit(
        hint,
        (
            settings.WIDTH // 2 - hint.get_width() // 2,
            settings.HEIGHT // 2
        )
    )

elif state == "playing":
    game.update(keys)
    game.draw(screen, effects)
    items.draw_hud(screen, game.player, font)

    if game.finished:
        state = "end"
        effects.play("win" if game.win else "lose")

elif state == "end":
    game.draw(screen, effects)
    items.draw_hud(screen, game.player, font)

    if game.win:
        text = big_font.render("ВЫ ВЫБРАЛИСЬ!", True, colors.GREEN)
    else:
        text = big_font.render("ВАС ПОЙМАЛИ", True, colors.RED)

    hint = font.render(
        "Нажми R, чтобы начать заново",
        True,
        colors.WHITE
    )

    screen.blit(
        text,
        (
            settings.WIDTH // 2 - text.get_width() // 2,
            settings.HEIGHT // 2 - 60
        )
    )

    screen.blit(
        hint,
        (
            settings.WIDTH // 2 - hint.get_width() // 2,
            settings.HEIGHT // 2 + 20
        )
    )

effects.update()
pygame.display.flip()
clock.tick(settings.FPS)
pygame.quit()
