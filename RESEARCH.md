# Research

The original is Go Draw, one of four games on Mattel Electronics' Computer Gin
of 1979. Its manual describes every button and message, and shows the
handheld.

## Sources

Read in December 2026:

- **Manual:** the instructions of [Mattel's Computer
  Gin](https://archive.org/details/manuals-handheld-games-Mattel-ComputerGin)
  at the Internet Archive
- **Rules of the traditional game:** Pagat on [Go
  Fish](https://www.pagat.com/quartet/gofish.html)

## How the original plays

| Fact | Finding | Source |
|---|---|---|
| Screen | liquid crystal, with a fixed place for each of 52 cards, black and red | manual |
| Rows | spades, hearts, diamonds, clubs, from ace to king | manual, pictures |
| Buttons | DRAW, SELECT, DISCARD, DEAL/GIN, COMP, SCORE | manual |
| Deal | ten cards each, you begin | manual |
| Asking | SELECT a card, then DRAW | manual |
| Answers | DISCARD gives your cards, DRAW says go draw, and nothing else works | manual |
| Turn | one ask each, ended with DISCARD | manual |
| Messages | GO DRAW, THANKS, an asterisk for the machine's turn, and a question mark | manual |
| End | an empty hand, or an empty deck with NO GIN | manual |
| Score | one spade for each of your sets, one diamond for each of the machine's | manual |

## Guesses and choices

- How the machine chose what to ask for. Here it remembers your questions,
  which is what the manual's strategy tip suggests.
- That it made no sound. The box says that it is quiet.
- The manual lets a new card flash after GO DRAW. When the machine gives
  cards, it does not say which card flashes, so here it stays the same one.

## Not in the original

- The sounds that tell a blind player what the lights show, and all speech.
  One setting turns them off.
- All sounds and speech
- Left Arrow to go back to the card before
- The machine says what to press if a button does not work

## Rules of the extended Go Fish

- Two or three players get seven cards, four players five. - After a good ask,
or after fishing the rank that was asked for, the same player asks again. - A
player with an empty hand draws one card on their turn and asks for it. With
an empty deck they are out. - The game ends when all 13 books are made (7 with
28 cards). Players with equally many books win together.

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. The manual
and pictures were only used to learn how it plays and what it looks like.
