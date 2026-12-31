# LED Go Fish

Go Fish for blind and sighted players. You can play it entirely by ear. The
original game is Go Draw, one of the four games of Mattel's Computer Gin of
1979, with its screen of 52 card places and its six buttons. Both kinds of
player play the same game by the same rules.

The extended games are the traditional Go Fish for two to four players, with
computer players that remember what they heard.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-go-fish/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it. If there is no release yet, run it from
the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

This plays the game Go Draw of Mattel's Computer Gin of 1979. Collect sets of
all four cards of one rank. You play against the machine.

Press N for DEAL. You both get ten cards. Space or Right Arrow is SELECT: it
goes to your next card, which flashes.

Press D for DRAW to ask the machine for all cards of that rank. If it has
some, you get them all. If not, it says GO DRAW, and you draw a card. Then
press X for DISCARD to end your turn. There is one ask in each turn.

The machine asks with an asterisk and a question mark. If you have that rank,
press X for DISCARD to give the cards. If you have none, press D for DRAW, and
the machine draws.

Four cards of a rank are laid down by themselves. The game ends when somebody
has no cards, or when the deck is empty. Most sets win.

After a game, C is COMP and shows the machine's cards, K is SCORE and shows
the sets, and N deals again. The handheld made no sounds, so all the sounds
are help for blind players.

| Key | What it does |
|---|---|
| N | DEAL/GIN: deal |
| Space or Right Arrow | SELECT: the next card |
| D | DRAW: ask, or say go draw |
| X | DISCARD: give the cards, or end your turn |
| C | COMP: the machine's cards, after a game |
| K | SCORE: the sets, after a game |
| Left Arrow | Back to the card before (added) |
| H | Your cards |
| T | The table |
| S | The sets |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original game

Options:

- **Computer speed:** slow; regular; fast. At first regular. How long the
  computer waits before it plays.

### The extended games

- **Go Fish:** the traditional game against one to three computer players
- **Go Fish, two players:** for two people at one keyboard. The cards are
  hidden until the next player presses Enter.

Options:

- **Computer players:** easy; regular; hard. At first regular. How well they
  remember what they heard.
- **Computer speed:** slow; regular; fast. At first regular. How long the
  computer waits before it plays.
- **Opponents:** 1; 2; 3. At first 2. In the extended games.
- **Cards in the deck:** 52; 28. At first 52. 28 cards are the ranks from 8 to
  ace, for a short game. It has its own high score.
- **Notebook:** on or off. At first on. N tells what everybody could know from
  the questions.
- **Practice:** Go Fish with the notebook; Who asked?.

## How to play the extended games

### Go Fish

Collect books: all four cards of one rank. Two or three players get seven
cards each, and four players five.

Left and Right Arrow go through the ranks in your hand. Up and Down Arrow
choose whom to ask. Press Enter: you hear the question. Press Enter once more
to ask it.

If the player has cards of that rank, you get all of them and ask again. If
not, you go fish and draw a card. If it is the rank you asked for, it is shown
and you ask again. Or else your turn ends.

A book is laid down by itself. If you have no cards on your turn, you draw one
and go on. With an empty deck you wait.

The game ends when all books are made. Most books win, and more than one
player can win.

H reads your cards, T tells how many cards everybody has, S the books, and L
what you can ask for. N is the notebook: what everybody at the table could
know from the questions. You can turn it off in the options and remember by
yourself.

| Key | What it does |
|---|---|
| Left and Right Arrow | Go through your ranks |
| Up and Down Arrow | Whom to ask |
| Enter or Space | Ask, or go on |
| H | Your cards |
| T | The table |
| L | What you can ask for |
| N | The notebook |
| S | The books |

### Who asked?

You hear what Ada, Bruno and Clara ask for. Who asks for a rank also has it.
Then you are asked who has one of the ranks. Press 1 for Ada, 2 for Bruno or 3
for Clara. There are eight rounds, and they get longer.

| Key | What it does |
|---|---|
| 1, 2 or 3 | Ada, Bruno or Clara |
| Q | Hear it again |

## Practice

Practice is in Options, when Game type is extended.

- **Go Fish with the notebook:** the notebook is always on, and nothing counts
  for the high scores
- **Who asked?:** eight rounds: hear some questions and say who has a rank

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick, right | SELECT: the next card. |
| Directional pad or left stick, left | Back to the card before (added). |
| A | SELECT: the next card. |
| B | DISCARD: give the cards, or end your turn. |
| X | Your cards. |
| Y | DRAW: ask, or say go draw. |
| Left bumper | DEAL/GIN: deal. |
| Right bumper | The sets. |
| Right stick, up and down | Choose one of these, and press the stick to do it: COMP: the machine's cards, after a game; SCORE: the sets, after a game; The table. |

### Go Fish

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Go through your ranks. |
| Directional pad or left stick, up and down | Whom to ask. |
| A | Ask, or go on. |
| X | Your cards. |
| Y | The notebook. |
| Left bumper | The table. |
| Right bumper | What you can ask for. |
| Right trigger | The books. |

### Who asked?

| Control | What it does |
| --- | --- |
| A | Bruno. |
| B | Clara. |
| X | Ada. |
| Y | Hear it again. |
| Right stick, left and right | Choose a character. Press the stick to type it. Ada, Bruno or Clara. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Go Fish`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game. The
  handheld made none, so in the original game there are none.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDGoFishSetup-<version>.exe` with Inno Setup 6. If Inno Setup is
not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `classic.py`: the rules of the original, after its manual
- `handheld.py`: keys, words and picture of the original
- `game.py`: the rules of Go Fish and the computer's play
- `tables.py`: keys, words and sounds at the table, and the drill
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `cards.py`: cards: the deck, their names and how they look
- `cardplay.py`: a hand to walk through, shared by the card games
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Go Fish is open source under the [MIT License](LICENSE). It is by Ken
Perry and builds on [LED Baseball](https://github.com/krperry/led-baseball)
and [LED Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Mattel, and contains no part
of its programs, manuals, recordings or artwork.
