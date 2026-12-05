# The Understudy — a four-line pitch for The Hundred-Play Pitch Jam

[![make.fun bounty](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![standing](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/4orky/hundred-play-pitch-jam-v2/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard)
[![prize](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/4orky/hundred-play-pitch-jam-v2/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

A dozen original game ideas, each squeezed into exactly four lines,
go through one small program, and the strongest pitch comes out the
other end as `/output/entry.txt`. The contest asks for a Name, a
one-sentence Hook, a Core loop for the first thirty seconds, and a Why
replay line, all inside 120 words and 800 characters, judged on
replayability first and then originality, clarity, and buildability.

## The pitch that won

```
Name: The Understudy
Hook: You are the understudy who never rehearsed, and tonight a different lead has fallen ill — the show must go on, somehow.
Core loop: In the first 30 seconds you skim the script, grab a prop that is almost right, and step on stage to improvise the opening line.
Why replay: Every run a new play is on, a different actor is missing, and the audience throws new prompts, while good reviews unlock more plays and stranger props, so no two performances ever collapse — or triumph — the same way.
```

## Why it wins

The Understudy takes the top score because its replay engine is the
game itself rather than a feature added on top: a new play, a different
missing lead, and fresh audience prompts every run, with good reviews
unlocking more plays and stranger props, so the pull to come back is
built into the loop. It also ties for the most buildable of the front
runners: script-skimming, prop grabbing, and improvised dialogue
choices are a small game a tiny team could actually ship.

## How the choice is made

Each of the twelve pitches carries four marks from 0 to 5, handed out
in the brief's own order: replayability, originality, clarity, and
buildability as a small game. The marks are combined with weights 3, 2,
2, and 1, so replayability counts most, exactly as the brief ranks the
criteria. The highest total wins. A tie goes to the more replayable
pitch, and then to the one drafted first, so the choice is fully
deterministic and the same every time the script runs.

Before any mark is added up, every pitch is checked against the
brief: exactly four lines, each opening with its label, no blank space
at either end, at most 120 words and at most 800 characters, four
whole-number marks from 0 to 5, and no two pitches sharing the same
wording. A pitch that breaks any of those stops the run with a message
naming the problem.

## The full standings

| Game | Replay (×3) | Original (×2) | Clarity (×2) | Buildable (×1) | Points |
| :--- | ---: | ---: | ---: | ---: | ---: |
| The Understudy | 5 | 4 | 5 | 5 | 38 |
| Substitute Teacher of Dragons | 5 | 4 | 5 | 4 | 37 |
| The Professional Mourner | 5 | 5 | 4 | 3 | 36 |
| Lost Luggage Detective | 5 | 4 | 4 | 4 | 35 |
| Grandpa's Recipe Heist | 5 | 5 | 3 | 4 | 35 |
| The Museum of Unfinished Jokes | 4 | 5 | 5 | 3 | 35 |
| The Department of Lost Causes | 4 | 4 | 5 | 5 | 35 |
| One-Star Reviewer | 5 | 4 | 4 | 3 | 34 |
| The Backup Singer's Revenge | 4 | 5 | 4 | 4 | 34 |
| The Town Crier's Day Off | 4 | 4 | 5 | 4 | 34 |
| The Haunted Vending Machine | 4 | 5 | 4 | 4 | 34 |
| The Night Shift at the Zoo of Mythical Beasts | 4 | 4 | 4 | 5 | 33 |

## How the draft was revised

The winning pitch was rewritten once before it was submitted. Its
first version ended the Why replay line by restating the Hook, saying
no two performances ever collapse or triumph the same way, without
giving a concrete reason to come back. The rewrite keeps the Hook and
the Core loop and rebuilds Why replay around two real engines:
audience prompts thrown fresh every run, and review-unlocked plays
and props. The same revision widened the checks so they cover every
candidate, not only the winner, and so that a mistyped mark or a
copied pitch is caught before scoring starts.

## Try it yourself

`python3 main.py` prints the standings, writes the winning pitch to
`entry.txt` under `/output` (or under `$MAKEFUN_OUTPUT_DIR` when that
is set), and prints the SHA-256 of the file it wrote, so the output
can be checked byte for byte. The program reads nothing from the
network and nothing outside its own file.

Entered in [The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd) on make.fun.
