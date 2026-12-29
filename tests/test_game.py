"""The rules of Go Fish, the computer's play, and the table."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

from cards import card, cards
from game import GoFish
from main import App
from players import OVER


def ready(*hands, deck="", actor=0, level=1):
    game = GoFish("ABCD"[:len(hands)], range(len(hands)), 1, level)
    game.hands, game.deck = [cards(h) for h in hands], cards(deck)
    game.books = [[] for _ in hands]
    game.public = [{} for _ in hands]
    game.turn(actor)
    game.take_events()
    return game


def everything(game):
    return ([c for h in (*game.hands, game.deck) for c in h],
            4 * sum(map(len, game.books)))


@pytest.mark.parametrize("count, each", ((2, 7), (3, 7), (4, 5)))
def test_the_deal(count, each):
    for seed in range(20):
        game = GoFish("ABCD"[:count], range(count), seed)
        cards_, booked = everything(game)
        assert len(set(cards_)) + booked == 52
        assert ("dealt", each) in game.events


def test_only_ranks_you_have():
    game = ready("7S 2D", "7H 9C", deck="3C 4C")
    assert not game.ask(1, 9) and not game.ask(0, 7) and not game.ask(5, 7)
    assert game.actor == 0


def test_a_good_ask_goes_on():
    game = ready("7S 2D", "7H 7C 9C", deck="3C 4C")
    game.ask(1, 7)
    assert len(game.has(0, 7)) == 3 and game.actor == 0
    game.ask(1, 2)                               # draws the 4: not a 2
    assert game.actor == 1 and card("4C") in game.hands[0]


def test_the_right_card_is_fished():
    game = ready("7S 2D", "9C", deck="3C 7D")
    game.ask(1, 7)
    assert game.actor == 0 and "lucky" in [e[0] for e in game.events]


def test_books_and_empty_hands():
    game = ready("7S 7C 7D", "7H", "9C", deck="3C 4C")
    game.ask(1, 7)
    assert game.books[0] == [7]
    assert game.hands[0] == cards("4C")          # drew one, still to ask
    game.ask(2, 4)                               # draws the 3, no luck
    assert game.actor == 2 and not game.hands[1]     # player 2 must wait


def test_the_end_and_a_tie():
    game = ready("7S 7C 7D", "7H")
    game.books = [[], [5]]
    game.ask(1, 7)
    assert game.state == OVER and ("game over", [0, 1]) in game.events


@pytest.mark.parametrize("count", (2, 3, 4))
@pytest.mark.parametrize("short", (False, True))
def test_whole_games_make_all_books(count, short):
    for level in range(3):
        game = GoFish("ABCD"[:count], (), level, level, 0.01, short)
        for _ in range(4000):
            if game.state == OVER:
                break
            game.update(0.03)
            found, booked = everything(game)
            assert len(found) + booked == (28 if short else 52)
        assert game.state == OVER
        assert sum(map(len, game.books)) == (7 if short else 13)


def test_memory_makes_better_players():
    won = [0, 0]
    for seed in range(100):
        game = GoFish("ABC", (), seed, 2, 0.01)
        while game.state != OVER:
            game.level = 2 if game.actor == 0 else 0
            game.wait = 0
            game.step()
        won[len(game.books[1]) > len(game.books[0])] += 1
    assert won[0] > won[1] + 10


def test_what_everybody_knows_is_true():
    for seed in range(20):
        game = GoFish("ABC", (), seed, 2, 0.01)
        while game.state != OVER:
            game.wait = 0
            game.step()
            for seat, known in enumerate(game.public):
                for rank, count in known.items():
                    have = len(game.has(seat, rank))
                    assert have >= count and (count or not have)


@pytest.mark.parametrize("level", (0, 1, 2))
def test_the_computer_does_not_look(level):
    found = set()
    for swap in range(4):
        game = ready("KC 3C 7D 9S", "5S 9H KD 3D", "2S 4S 6S", level=level,
                     deck="AS AC AD 2C 4D", actor=1)
        hidden = game.hands[0] + game.hands[2] + game.deck
        random.Random(swap).shuffle(hidden)
        game.hands[0], game.hands[2] = hidden[:4], hidden[4:7]
        game.deck = hidden[7:]
        game.public[2][5] = 1
        game.dice.seed(3)
        game.choose(1)
        found.add(game.asks[0][:3])
    assert len(found) == 1


# ---- at the table --------------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option("Game type", "extended")
    return app


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    run_for(app, 3, 0.05)
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 4
    app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game" and app.count_in <= 0


def wait(app):
    for _ in range(4000):
        app.update(0.05)
        if not app.game.moving and not app.pending and (
                app.game.human_turn or app.game.state == OVER):
            return
    pytest.fail("still moving")


def test_a_game_by_ear_and_no_secrets(app):
    app.start_play("Go Fish", 6)
    g, known, shown = app.game, set(), 0
    for turn in range(300):
        wait(app)
        for kind in app.spoken[shown:]:          # cards given openly
            known |= {c for h in (*g.hands, g.deck) for c in h
                      if f"gets the {c.name}" in kind or
                      f", the {c.name}" in kind or f"and the {c.name}"
                      in kind or f"fishes the {c.name}" in kind
                      or c.name in kind and "gets the" in kind}
        shown = len(app.spoken)
        known |= set(g.hands[0])
        if g.state == OVER:
            break
        for key in app.now.questions():
            app.key(key)
        told = " ".join(app.spoken)
        hidden = {c for h in g.hands[1:] for c in h} | set(g.deck)
        assert not [c for c in hidden - known if c.name in told]
        app.draw()
        app.key((pygame.K_RIGHT, pygame.K_LEFT, pygame.K_END)[turn % 3])
        app.key(pygame.K_DOWN)
        before = len(g.asks)
        app.key(pygame.K_RETURN)
        assert "?" in app.spoken[-1] and len(g.asks) == before
        app.key(pygame.K_RETURN)
        assert len(g.asks) == before + 1
    assert g.state == OVER and "All books" in app.spoken[-1]
    assert heard(app, "go_fish")


def test_the_notebook_can_be_closed(app):
    app.set_option("Notebook", "off")
    app.start_play("Go Fish", 6)
    wait(app)
    app.key(pygame.K_n)
    assert "is off" in app.spoken[-1]
    app.start_play("Go Fish with the notebook", 6)
    wait(app)
    app.key(pygame.K_n)
    assert "Ada:" in app.spoken[-1]


def test_two_players_hide_their_cards(app):
    app.start_play("Go Fish, two players", 4)
    seen = set()
    for _ in range(8):
        wait(app)
        if app.now.covered:
            app.key(pygame.K_h)
            assert "hidden" in app.spoken[-1]
            app.draw()
            app.key(pygame.K_RETURN)
        assert app.now.seat == app.game.actor
        seen.add(app.now.seat)
        app.key(pygame.K_RETURN)
        app.key(pygame.K_RETURN)
    assert seen == {0, 1}


def test_the_drill(app):
    app.start_play("Who asked?", 3)
    while app.game.state != OVER:
        app.key(getattr(pygame, f"K_{app.game.who}"))
    assert app.game.right == app.game.ROUNDS
