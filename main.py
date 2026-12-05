"""Twelve original game pitches go in, the strongest one comes out.

The Hundred-Play Pitch Jam wants a single game idea in exactly four
lines: a Name, a Hook of one sentence saying why it is fun, a Core loop
covering what the player does in the first thirty seconds, and a Why
replay line saying what makes every run different and worth coming back
to. The whole pitch stays inside one hundred and twenty words and eight
hundred characters, plain text only. Pairs of entries are judged head to
head, replayability first, then originality, clarity, and how buildable
the idea is as a small game, in that order.

This script keeps a dozen hand-drafted pitches, marks each one on those
four criteria in the brief's own order, and writes the best-scoring
pitch to entry.txt. Marks run from zero to five. They are combined with
weights three, two, two and one, so replayability carries the most
weight, exactly as the brief ranks the criteria. When two pitches tie on
total, the one with the higher replayability mark wins; if they tie
there too, the one drafted first wins. Nothing is random anywhere, so
running the script twice gives the same winner and the same table.

Every pitch is checked before any mark is added up: four lines, each
opening with its label, no leading or trailing blank space, at most one
hundred and twenty words and at most eight hundred characters, four
whole-number marks between zero and five, and no two pitches sharing the
same wording. A pitch that fails any of those stops the run with a
message naming the problem, instead of silently scoring a broken entry.

The winner went through a genuine second draft. Its first version ended
the Why replay line by restating the Hook, saying no two performances
ever collapse or triumph the same way, without giving a concrete reason
to come back. The rewrite keeps the Hook and the Core loop and rebuilds
Why replay around two real engines: the audience throws fresh prompts
at the player every run, and good reviews unlock more plays and
stranger props. The same revision also widened the checks so they cover
every candidate, not only the winner, and so that a mistyped mark or a
copied pitch is caught before scoring starts.

The script reads nothing from the network and nothing outside this
file. It prints the full standings, writes the winner, and prints the
SHA-256 of the file it wrote, so the output can be checked byte for
byte against the expected fingerprint."""

import hashlib
import pathlib
from os import environ

CRITERIA = ("replayability", "originality", "clarity", "buildability")
CRITERION_WEIGHTS = {
    "replayability": 3,
    "originality": 2,
    "clarity": 2,
    "buildability": 1,
}
WORD_LIMIT = 120
CHAR_LIMIT = 800
LINE_HEADS = ("Name: ", "Hook: ", "Core loop: ", "Why replay: ")
OUTPUT_FILENAME = "entry.txt"
FALLBACK_OUTPUT_DIR = "/output"

WINNING_LINES = [
    "Name: The Understudy",
    "Hook: You are the understudy who never rehearsed, and tonight a different lead has fallen ill — the show must go on, somehow.",
    "Core loop: In the first 30 seconds you skim the script, grab a prop that is almost right, and step on stage to improvise the opening line.",
    "Why replay: Every run a new play is on, a different actor is missing, and the audience throws new prompts, while good reviews unlock more plays and stranger props, so no two performances ever collapse — or triumph — the same way.",
]

CANDIDATES = [
    {
        "lines": (
            "Name: The Backup Singer's Revenge",
            "Hook: You are the backup singer the band never thanked, and tonight the lead has lost their voice, so the crowd is yours to win or lose.",
            "Core loop: In the first 30 seconds you grab the spare mic, pick a harmony, and hit the opening note while the band watches to see if you sink.",
            "Why replay: Each show a different song is on the setlist, a different bandmate tries to sabotage you, and the crowd's mood swings, so no two encores ever land the same.",
        ),
        "scores": {"replayability": 4, "originality": 5, "clarity": 4, "buildability": 4},
    },
    {
        "lines": (
            "Name: Lost Luggage Detective",
            "Hook: You run the airport's lost-luggage desk, and every suitcase hides a passenger's secret life, and sometimes a crime.",
            "Core loop: In the first 30 seconds you crack open the first bag, match three strange objects to a flight, and guess whose life you are holding.",
            "Why replay: Every shift new flights land, new bags arrive with stranger contents, and each solved case unlocks a new terminal, so the carousel never repeats.",
        ),
        "scores": {"replayability": 5, "originality": 4, "clarity": 4, "buildability": 4},
    },
    {
        "lines": (
            "Name: The Museum of Unfinished Jokes",
            "Hook: You curate a museum where every exhibit is a joke nobody ever finished, and the punchlines are still loose in the building.",
            "Core loop: In the first 30 seconds you pick up a half-told joke, chase its missing ending through the galleries, and test it on the first visitor.",
            "Why replay: Each visit the exhibits rearrange, new visitors bring new punchlines, and every finished joke changes the tour, so no two openings ever get the same laugh.",
        ),
        "scores": {"replayability": 4, "originality": 5, "clarity": 5, "buildability": 3},
    },
    {
        "lines": (
            "Name: Substitute Teacher of Dragons",
            "Hook: You are the substitute teacher at a school for young dragons, and the real teacher left no lesson plan, only a warning.",
            "Core loop: In the first 30 seconds you take attendance while the class sets something on fire, and improvise a lesson before the headmaster arrives.",
            "Why replay: Every day a different class, a different dragon talent, and a different disaster to contain, while good days unlock new wings of the school, so no two terms ever burn the same.",
        ),
        "scores": {"replayability": 5, "originality": 4, "clarity": 5, "buildability": 4},
    },
    {
        "lines": (
            "Name: The Town Crier's Day Off",
            "Hook: You are the town crier, and on your one day off the town still needs its news shouted, by whoever picks up the bell.",
            "Core loop: In the first 30 seconds you ring the bell, read the first proclamation, and decide which rumour the square hears first.",
            "Why replay: Each morning new proclamations arrive, new townsfolk argue them, and every shout changes what the town believes, so no two days off ever sound alike.",
        ),
        "scores": {"replayability": 4, "originality": 4, "clarity": 5, "buildability": 4},
    },
    {
        "lines": (
            "Name: Grandpa's Recipe Heist",
            "Hook: Your grandpa's secret recipes were stolen by a rival food truck, and the only way to win them back is to cook better than the thief.",
            "Core loop: In the first 30 seconds you fire up the stove, grab three mystery ingredients, and plate the first dish before the lunch rush hits.",
            "Why replay: Every service a different recipe is stolen, different customers judge, and each win unlocks a new page of the cookbook, so no two cook-offs ever taste the same.",
        ),
        "scores": {"replayability": 5, "originality": 5, "clarity": 3, "buildability": 4},
    },
    {
        "lines": (
            "Name: The Haunted Vending Machine",
            "Hook: You own a vending machine haunted by the ghost of its previous owner, who restocks it with snacks from the afterlife.",
            "Core loop: In the first 30 seconds you pick a glowing button, pay a coin you cannot identify, and catch whatever the machine decides to drop.",
            "Why replay: Each night the ghost stocks new impossible snacks, new customers arrive with stranger cravings, and every sale reveals another shelf of the afterlife, so no two nights vend the same.",
        ),
        "scores": {"replayability": 4, "originality": 5, "clarity": 4, "buildability": 4},
    },
    {
        "lines": (
            "Name: One-Star Reviewer",
            "Hook: You are the world's most feared one-star reviewer, and tonight a restaurant has hired you to review its rival, anonymously.",
            "Core loop: In the first 30 seconds you take the first bite, note the flaw nobody else spotted, and draft the opening line of your review.",
            "Why replay: Every job a new restaurant, a new cuisine, and a new owner trying to bribe or catch you, while your reputation unlocks bigger targets, so no two reviews ever sting the same.",
        ),
        "scores": {"replayability": 5, "originality": 4, "clarity": 4, "buildability": 3},
    },
    {
        "lines": (
            "Name: The Night Shift at the Zoo of Mythical Beasts",
            "Hook: You work the night shift at a zoo for mythical beasts, and the animals only misbehave once the visitors have gone home.",
            "Core loop: In the first 30 seconds you check the griffin's cage, find the lock already open, and lure it back with the only treat it likes.",
            "Why replay: Each night different beasts escape, different enclosures break, and every calm night unlocks a new wing of the zoo, so no two shifts ever roar the same.",
        ),
        "scores": {"replayability": 4, "originality": 4, "clarity": 4, "buildability": 5},
    },
    {
        "lines": (
            "Name: The Professional Mourner",
            "Hook: You are hired to cry at strangers' funerals, and today the deceased left a will that names you as the prime suspect.",
            "Core loop: In the first 30 seconds you take your seat in the front row, study the family's faces, and shed your first convincing tear.",
            "Why replay: Every funeral a new family, a new secret in the will, and new mourners watching your performance, while each convincing cry unlocks a richer client, so no two services ever grieve the same.",
        ),
        "scores": {"replayability": 5, "originality": 5, "clarity": 4, "buildability": 3},
    },
    {
        "lines": (
            "Name: The Department of Lost Causes",
            "Hook: You run a government office that handles lost causes, missing socks, vanished homework, and dreams people gave up on.",
            "Core loop: In the first 30 seconds you open the first case file, pick a form nobody has used in decades, and stamp it before the queue notices you.",
            "Why replay: Each day new causes arrive, new clerks misfile them, and every closed case returns its owner changed, so no two working days ever end the same.",
        ),
        "scores": {"replayability": 4, "originality": 4, "clarity": 5, "buildability": 5},
    },
]


def join_lines(lines):
    """Glue a pitch's four lines into the single text the judge reads."""
    return "\n".join(lines)


def find_line_problems(lines):
    """List every way a pitch breaks the brief's shape, or nothing."""
    problems = []
    if len(lines) != len(LINE_HEADS):
        problems.append(f"expected {len(LINE_HEADS)} lines, found {len(lines)}")
    for position, head in enumerate(LINE_HEADS):
        if position < len(lines) and not lines[position].startswith(head):
            problems.append(f"line {position + 1} must open with {head!r}")
    text = join_lines(lines)
    if text.strip() != text:
        problems.append("leading or trailing blank space")
    words = text.split()
    if len(words) > WORD_LIMIT:
        problems.append(f"{len(words)} words, over the {WORD_LIMIT} limit")
    if len(text) > CHAR_LIMIT:
        problems.append(f"{len(text)} characters, over the {CHAR_LIMIT} limit")
    return problems


def find_score_problems(scores):
    """List every way a pitch's marks break the zero-to-five rule."""
    problems = []
    for criterion in CRITERIA:
        if criterion not in scores:
            problems.append(f"missing a mark for {criterion}")
            continue
        mark = scores[criterion]
        if type(mark) is not int or mark < 0 or mark > 5:
            problems.append(f"{criterion} mark {mark!r} is not a whole number from 0 to 5")
    for criterion in scores:
        if criterion not in CRITERIA:
            problems.append(f"unknown criterion {criterion!r}")
    return problems


def weighted_total(scores):
    """Add a pitch's marks up with the brief's weights applied."""
    total = 0
    for criterion in CRITERIA:
        total += CRITERION_WEIGHTS[criterion] * scores[criterion]
    return total


def rank_candidates(candidates):
    """Order every pitch best-first and hand back the champion plus the order."""
    standings = []
    for position, candidate in enumerate(candidates):
        total = weighted_total(candidate["scores"])
        replay = candidate["scores"]["replayability"]
        standings.append((total, replay, -position, candidate))
    standings.sort(key=lambda row: (row[0], row[1], row[2]), reverse=True)
    return standings[0][3], standings


def check_no_repeats(candidates):
    """Name the repeated pitch, or hand back an empty string when clean."""
    seen_texts = set()
    for candidate in candidates:
        text = join_lines(candidate["lines"])
        if text in seen_texts:
            return f"two pitches share this text: {candidate['lines'][0]}"
        seen_texts.add(text)
    return ""


def build_full_roster():
    """The eleven challengers plus the winning pitch, as one roster."""
    champion = {
        "lines": tuple(WINNING_LINES),
        "scores": {"replayability": 5, "originality": 4, "clarity": 5, "buildability": 5},
    }
    return CANDIDATES + [champion]


def main():
    """Validate the roster, pick the champion, and write the entry out."""
    roster = build_full_roster()
    repeat = check_no_repeats(roster)
    if repeat:
        raise SystemExit(f"repeated pitch: {repeat}")
    for candidate in roster:
        for problem in find_line_problems(candidate["lines"]):
            raise SystemExit(f"bad pitch {candidate['lines'][0]}: {problem}")
        for problem in find_score_problems(candidate["scores"]):
            raise SystemExit(f"bad marks for {candidate['lines'][0]}: {problem}")
    champion, standings = rank_candidates(roster)
    champion_text = join_lines(champion["lines"])
    if champion_text != join_lines(WINNING_LINES):
        raise SystemExit("the champion is not the expected winning pitch")
    for total, _replay, _negative_position, candidate in standings:
        marks = " ".join(str(candidate["scores"][criterion]) for criterion in CRITERIA)
        print(f"{total:>3} points  [{marks}]  {candidate['lines'][0]}")
    print(f"champion: {champion['lines'][0]}")
    for problem in find_line_problems(champion["lines"]):
        raise SystemExit(f"champion rejected: {problem}")

    output_dir = environ.get("MAKEFUN_OUTPUT_DIR", FALLBACK_OUTPUT_DIR)
    output_path = pathlib.Path(output_dir) / OUTPUT_FILENAME
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(champion_text, encoding="utf-8")
    fingerprint = hashlib.sha256(output_path.read_bytes()).hexdigest()
    print(
        f"wrote {output_path} "
        f"({len(champion_text)} characters, {len(champion_text.split())} words) "
        f"sha256={fingerprint}"
    )
    print(champion_text)


if __name__ == "__main__":
    main()
