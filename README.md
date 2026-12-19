```text
      _________          _________          _________
     |  _____  |        |  _____  |        |  _____  |
     | |     | |        | |     | |        | |     | |
     | |  1  | |        | |  2  | |        | |  3  | |
     | |     | |        | |     | |        | |     | |
     | |    o| |        | |    o| |        | |    o| |
     | |     | |        | |     | |        | |     | |
     |_|_____|_|        |_|_____|_|        |_|_____|_|
         (?)                (?)                (?)
         /|\                /|\                /|\
         / \                / \                / \
       truth?              lie?               mood?

                     o/                     \(O_O)/
                    /|       < < < < <         | |
                    / \                       /   \
                    you                    the monster

          one question. one door. a million tries.
```

a small game i wrote years ago, back when i didn't even use git. it is my
own twist on the old riddle of the two guards: one always tells the
truth, one always lies, and you have one question to find the right door
([knights and knaves](https://en.wikipedia.org/wiki/Knights_and_Knaves)).


## the twist

three doors, three guards, and only one door leads to freedom. one guard
tells the truth, one lies, and the third answers depending on his mood.
a monster is behind you, so you get one question, to whichever guard
reaches you first. you don't know which one he is.

this cannot be solved for sure. if the guard you ask happens to be the
moody one, his answer tells you nothing, and you only get one question.
the famous version with a random god
([the hardest logic puzzle ever](https://en.wikipedia.org/wiki/The_Hardest_Logic_Puzzle_Ever))
gives you three questions for that reason.

so the game does not promise certainty. it plays the scene a million
times and shows you what the guards did. you have to read the numbers
and pick a door.


## play

python 3, nothing to install.

    python3 logicgame1.py

1. ask your question. `hint1` and `hint2` help, `exit` quits.
2. the game runs the scene 1,000,000 times (a couple of seconds) and
   prints a number for each door.
3. pick `door1`, `door2` or `door3`.


<details>
<summary>spoiler: how it works</summary>

the question is accepted if it asks about all the guards, for example
"if i asked each one of you, which door would they point to?".

in every one of the million runs each guard gives points to the doors:

    truth teller   2 to every door
    liar           1 to the freedom door, 3 to each other door
    moody guard    half the time 1 to the freedom door, 2 to each other,
                   half the time 2 to the freedom door, 1 to each other

on average the freedom door gets 2 + 1 + 1.5 = 4.5 points per run and
each other door gets 2 + 3 + 1.5 = 6.5. out of 17.5 points in total, that
is 4.5 / 17.5, about 25.7%, for the freedom door and about 37.1% for each
of the others.

the door to freedom is always the one with the smallest number.

</details>


## add your own

i don't have the time to keep this going myself. if you want to build a
small library of logic games like this, ones that are not trivial, fork
the repo and add yours. i will jump in when i can.

- one file per game: `logicgame2.py`, `logicgame3.py`, ...
- plain python, standard library only, runs in the terminal.
- a riddle where thinking beats guessing. a twist on a known one is fine,
  just say which one in the readme.
- open a pull request.


## license

GPL-3.0, see `LICENSE`.
