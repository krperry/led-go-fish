"""Draws LED Go Fish: the old card handheld, and a table for more players."""
import pygame

from cards import CardPanel, rank_short
from panel import BLACK, RED, WHITE

LCD, INK, LCD_RED = (178, 186, 164), (24, 28, 26), (176, 36, 40)
BUTTONS = (("DRAW", pygame.K_d), ("SELECT", pygame.K_SPACE),
           ("DISCARD", pygame.K_x), ("DEAL\nGIN", pygame.K_n),
           ("COMP", pygame.K_c), ("SCORE", pygame.K_k))


class Board(CardPanel):
    CASE, TRIM = (18, 60, 76), (120, 220, 230)

    def gin(self, surface, cells, message, asterisk, question) -> None:
        """A light case with a black field: a grille, a screen with a fixed
        place for each of the 52 cards, and six buttons.
        """
        ink, red, back = INK, LCD_RED, LCD
        if self.contrast:
            ink, red, back = WHITE, WHITE, BLACK
        self.body(surface, (50, 140, 1100, 530), (204, 200, 188), radius=26)
        pygame.draw.rect(surface, (14, 14, 16), (80, 170, 1040, 390),
                         border_radius=18)
        pygame.draw.rect(surface, (14, 14, 16), (800, 500, 320, 140),
                         border_radius=18)
        for y in range(196, 260, 14):    # the grille
            pygame.draw.line(surface, (150, 150, 146), (100, y), (168, y),
                             5)
        screen = pygame.Rect(186, 190, 634, 350)
        pygame.draw.rect(surface, back, screen, border_radius=6)
        pygame.draw.rect(surface, (110, 112, 108), screen, 4,
                         border_radius=6)
        if message:
            self.text(surface, message, (270, 214), 24, ink)
        if asterisk:
            self.text(surface, "*", (212, 420), 62, ink)
        if question:
            self.text(surface, "?", (212, 330), 48, ink)
        for row, suit in enumerate("SHDC"):
            for column in range(13):
                if (suit, column) not in cells:
                    continue
                box = pygame.Rect(236 + column * 44, 236 + row * 74, 42, 68)
                color = red if suit in "HD" else ink
                pygame.draw.rect(surface, color, box, 2, border_radius=5)
                self.text(surface, rank_short(column + 1 if column else 14),
                          (box.x + 15, box.y + 18), 24, color)
                self.pip(surface, suit, (box.x + 27, box.y + 48), 11, color)
        for i, (label, key) in enumerate(BUTTONS):
            x, y = 846 + i % 3 * 88, 230 + i // 3 * 130
            self.text(surface, label.split("\n")[0], (x + 34, y - 14), 15,
                      WHITE)
            self.key(surface, (x, y, 68, 62), "", key, (176, 174, 166))
            if "\n" in label:
                self.text(surface, "GIN", (x + 34, y + 80), 15, WHITE)
        self.text(surface, "GO DRAW", (960, 560), 34, WHITE)
        for i, suit in enumerate("SCHD"):
            self.pip(surface, suit, (912 + i * 32, 602), 11, WHITE)

    def pond(self, surface, stock, books) -> None:
        """The deck, and the books of each player."""
        self.card(surface, (90, 300, 104, 150), None)
        self.text(surface, f"DECK {stock}", (142, 470), 20)
        for i, (name, ranks) in enumerate(books):
            y = 306 + i * 46
            image = self.font(20).render(f"{name}: {len(ranks)}", True,
                                         WHITE)
            surface.blit(image, (260, y))
            for j, rank in enumerate(ranks):
                self.segments(surface, 420 + j * 50, y - 6, {
                    10: "10"}.get(rank, rank_short(rank)), 13, RED)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (24, 92, 116), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (90, 90, 844, 844), border_radius=80)
    pygame.draw.ellipse(big, RED, (230, 350, 480, 320))
    pygame.draw.polygon(big, RED, ((660, 510), (850, 350), (850, 670)))
    pygame.draw.circle(big, BLACK, (360, 470), 34)
