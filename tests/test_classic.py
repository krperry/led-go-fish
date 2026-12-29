"""The original Go Draw: its buttons, its turns and its end."""
import random

import pygame
import pytest
from helpers import make_app, run_for

from cards import card, cards
from classic import (ASK, ASKED, FISHED, MACHINE, READY, YOU, GoDraw, shown)
from players import OVER


def ready(mine, its, deck="2C 3C 4C 5C"):
    game = GoDraw(1, 0.01)
    game.deal()
    game.hands = [cards(mine), cards(its)]
    game.sets, game.deck, game.state = [[], []], cards(deck), ASK
    game.at = shown(game.hands[YOU])[0]
    game.take_events()
    return game


def kinds(game):
    return [event[0] for event in game.take_events()]


def test_before_the_deal():
    game = GoDraw(3)
    game.draw()
    game.look("comp")
    assert game.state == READY and kinds(game) == ["dead", "dead"]


def test_select_goes_around_the_hand():
    game = ready("KS AH AS 3D", "9C 9D")
    seen = [game.at]
    for _ in range(4):
        game.select()
        seen.append(game.at)
    assert seen == cards("AS AH 3D KS AS")


def test_all_cards_of_the_rank_come():
    game = ready("7S 2D", "7H 7D 9C")
    game.select()
    game.draw()
    assert len(game.has(YOU, 7)) == 3 and game.state == FISHED
    game.draw()                                  # one ask in each turn
    assert "dead" in kinds(game)
    game.discard()
    assert game.moving


def test_go_draw():
    game = ready("7S 2D", "8H 9C")
    game.draw()
    assert game.message == "GO DRAW" and game.at == card("5C")
    assert len(game.hands[YOU]) == 3 and len(game.deck) == 3


def test_the_machine_asks():
    game = ready("7S 7C 2D", "7H 9C 9D 9H")
    game.asking, game.state = 7, ASKED
    game.draw()                                  # you cannot hide them
    assert "you have it" in kinds(game)
    game.discard()
    assert game.message == "THANKS" and len(game.has(MACHINE, 7)) == 3
    game.asking, game.state = 9, ASKED
    game.discard()
    assert "you have none" in kinds(game)
    game.draw()
    assert game.state == ASK and len(game.deck) == 3


def test_a_set_and_the_end():
    game = ready("7S 7C 7D", "7H 9C 9D 9H")
    game.draw()
    assert game.sets[YOU] == [7] and game.state == OVER
    assert game.shows == "score"
    game = ready("7S 7C", "KH 9C 9D 9H", deck="2C")
    game.draw()                                  # the last card
    assert game.state == OVER and game.message == "NO GIN"
    game.look("comp")
    assert game.message == "MY CARDS"
    game.deal()
    assert game.state == ASK and len(game.hands[YOU]) == 10


def test_whole_games():
    ends = set()
    for seed in range(150):
        dice, game = random.Random(seed), GoDraw(seed, 0.01)
        game.deal()
        for _ in range(3000):
            if game.state == OVER:
                break
            if game.state == ASK:
                for _ in range(dice.randrange(6)):
                    game.select()
                game.draw()
            elif game.state == FISHED:
                game.discard()
            elif game.state == ASKED:
                (game.discard if game.has(YOU, game.asking)
                 else game.draw)()
            game.update(0.02)
            count = sum(map(len, game.hands)) + len(game.deck) + 4 * sum(
                map(len, game.sets))
            assert count == 52
        assert game.state == OVER
        ends.add(game.message)
    assert ends == {"NO GIN", "SCORE"}


def test_the_machine_does_not_look():
    found = set()
    for swap in range(4):
        game = ready("KC 3C 7D 9S", "5S 9H 9S 3C KH", "AS AC AD 2C 4D")
        game.heard, game.never = [13, 3], {3: 5}
        hidden = game.hands[YOU] + game.deck
        random.Random(swap).shuffle(hidden)
        game.hands[YOU], game.deck = hidden[:4], hidden[4:]
        found.add(game.choose())
    assert found == {13}


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    return app


def test_a_game_by_ear(app):
    app.start_play("The original game", 5)
    assert "Press N" in app.spoken[-1]
    app.key(pygame.K_n)
    g = app.game
    known = set()
    for _ in range(300):
        run_for(app, 1.5, 0.05)
        known |= set(g.hands[YOU])
        if g.state == OVER:
            break
        for key in (pygame.K_h, pygame.K_t, pygame.K_s):
            app.key(key)
        told = " ".join(app.spoken)
        assert not [c for c in g.hands[MACHINE] + g.deck
                    if c not in known and c.name in told]
        app.draw()
        if g.state == ASK:
            app.key(pygame.K_SPACE)
            app.key(pygame.K_d)
        elif g.state == FISHED:
            app.key(pygame.K_x)
        else:
            app.key(pygame.K_x if g.has(YOU, g.asking) else pygame.K_d)
    assert "N to deal again" in app.spoken[-1]
    app.key(pygame.K_c)
    assert "The machine had" in app.spoken[-1]
    app.draw()
    app.key(pygame.K_k)
    app.draw()
    app.key(pygame.K_n)
    assert g.state != OVER
