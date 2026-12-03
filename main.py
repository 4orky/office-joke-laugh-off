"""One-line office joke for the make.fun bounty u-pucuys-one-line-office-joke-laugh-off-6a6d93c1.

Fourteen drafts were scored against the judging brief, each marked on
five axes in the brief's own order: office centre first (a meeting, a
manager, a deadline, a cubicle or a commute), real laugh on first read,
fresh twist, tight wording, and landing for anyone who has sat in an
open-plan office this year. The best total wins and is written to
/output/entry.txt, byte for byte the same on every run.

Field check: all 535 existing submissions' titles were read before
drafting. Ruled out as already used: printer, Monday, standing-desk
raise, per-my-last-email, reply-all, commute-to-video-call,
meeting-about-meeting, quick sync, cubicle/desk plant, thermostat,
headphones-as-door, focus time, out-of-office, AI notetaker, 4:59 quick
question, Wi-Fi down, motion sensor, spreadsheet, HR-as-family,
hot-desking, Teams status, badge reader, expense claim, glass-room
values, deadline-moved, five-year-plan/retirement countdown, and the
copy-400-rows-from-PDF AI gag.
"""
import hashlib
import re
import sys
from dataclasses import dataclass
from pathlib import Path

# Destination file and the brief's length gate, in characters.
DESTINATION = Path("/output/entry.txt")
LIMIT = 200
SINGLE_LINE = re.compile(r"^[^\n\r]+$")


# A draft line plus its five craft marks, in the brief's own order.
@dataclass(frozen=True)
class Draft:
    line: str
    marks: tuple

    def total(self):
        return sum(self.marks)


# Fourteen drafts, strongest first by total; the note on each says why
# it won or lost.
DRAFTS = [
    # Second pass: v1 read "...six video calls — turns out a sick day
    # is just a meeting with a blanket." "Turns out" explained the
    # punchline before it landed, so it was cut; the em-dash now does
    # the work, the punch lands last, and the line drops to 96 chars.
    # Tight 8 -> 10, total 45 -> 47.
    Draft("I took a sick day and spent it on six video calls "
          "— a sick day is just a meeting with a blanket.",
          (10, 9, 9, 10, 9)),
    # Waist-up video-call outfit: a strong image, but the pandemic-era
    # outfit gag is a shape readers have met before.
    Draft("I wear a shirt for video calls and pyjama bottoms "
          "for everything else — my career is now decided from "
          "the waist up.",
          (9, 8, 8, 9, 9)),
    # The manager who never books, only appears: fresh ambush image,
    # but the second half explains the first half a beat too much.
    Draft("My manager never books meetings — he just appears "
          "behind my chair, so the carpet behind my desk is his "
          "office now.",
          (10, 8, 8, 8, 9)),
    # Glass-box review: a vivid open-plan image, but 128 chars and the
    # middle ("so forty colleagues watch my manager tell me") is wordy.
    Draft("My performance review is in the glass meeting room, "
          "so forty colleagues watch my manager tell me I'm "
          "'meeting expectations'.",
          (10, 8, 9, 7, 9)),
    # Two-voice deskmate: a clean two-beat turn, but the charger
    # borrow is a slightly familiar office beat.
    Draft("My deskmate's phone voice could close a merger; his "
          "real voice just asked to borrow my charger.",
          (9, 8, 8, 9, 9)),
    # Leaving at five sharp: very tight, but the centre is office
    # hours rather than a meeting, manager, deadline or cubicle.
    Draft("I leave the office at five sharp and my team reacts "
          "like I've announced my retirement.",
          (8, 8, 8, 10, 8)),
    # Intern runs the standup: a nice reversal, but two clauses long
    # and the punch ("like the rest of us") is gentle.
    Draft("Our intern started last week and already runs the "
          "standup — the manager just sits there now, like the "
          "rest of us.",
          (10, 8, 8, 7, 8)),
    # All-hands: two hundred people, one question. True, but "can you
    # hear me?" is itself a familiar gag.
    Draft("Our all-hands has two hundred people on it and the "
          "only question ever asked is 'can you hear me?'",
          (10, 7, 7, 9, 8)),
    # Seasonal-password rotation: a real laugh and very 2026, but the
    # centre is IT systems, not one of the brief's five office centres.
    Draft("My password expired again, so I changed Summer2026! "
          "to Autumn2026! and IT called it a security win.",
          (7, 8, 9, 9, 8)),
    # Coffee machine as favourite colleague: sweet, but a smile
    # rather than a snort, and the twist is mild.
    Draft("The coffee machine is my favourite colleague: it "
          "never books a meeting and never asks for a quick chat.",
          (9, 7, 7, 9, 8)),
    # Reorg coffee: relatable, but the punch is a shrug, not a turn.
    Draft("Our reorg moved my desk, my manager and my job title, "
          "and somehow I'm still the one who makes the coffee.",
          (9, 7, 7, 8, 8)),
    # Desk lunch creeping into dinner: tight, but the laugh is mild
    # and the shape is a plain observation.
    Draft("I eat lunch at my desk to finish early, which is how "
          "I ended up eating dinner at my desk too.",
          (8, 7, 7, 9, 8)),
    # First-day onboarding: three good beats, but setup-heavy and the
    # punch never quite snaps.
    Draft("On my first day they gave me a laptop with no password, "
          "a desk with no chair, and a meeting about belonging.",
          (9, 7, 7, 7, 8)),
    # Signing a stranger's leaving card: a true office ritual, but
    # wordy and the punch explains itself.
    Draft("My manager made me sign the leaving card of a man I've "
          "never met, so I wrote 'a true legend' — the most honest "
          "lie in this office.",
          (9, 7, 8, 6, 8)),
]


# Every draft must clear the brief's gate before it can be considered.
def vet(draft):
    text = draft.line
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"draft outside 1-{LIMIT} chars: {len(text)}")
    if not SINGLE_LINE.match(text):
        raise ValueError("draft must be exactly one line")
    if not text.strip():
        raise ValueError("draft is blank")
    if len(draft.marks) != 5 or any(mark < 0 or mark > 10 for mark in draft.marks):
        raise ValueError("draft needs five marks from 0 to 10")


# Best total wins; a tie goes to the shorter line so the choice is stable.
def choose(drafts):
    seen = set()
    for draft in drafts:
        if draft.line in seen:
            raise ValueError("two drafts share the same line")
        seen.add(draft.line)
    champion = None
    for draft in drafts:
        vet(draft)
        if champion is None:
            champion = draft
            continue
        ahead = draft.total() > champion.total()
        tied_and_shorter = draft.total() == champion.total() and len(draft.line) < len(champion.line)
        if ahead or tied_and_shorter:
            champion = draft
    return champion


# Write the winner, read it back, and prove it matches byte for byte.
def run():
    winner = choose(DRAFTS)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(winner.line, encoding="utf-8")
    DESTINATION.chmod(0o644)
    raw = DESTINATION.read_bytes()
    back = raw.decode("utf-8")
    if back != winner.line:
        print("error: entry file differs from the chosen line", file=sys.stderr)
        raise SystemExit(1)
    if not 1 <= len(back) <= LIMIT:
        print("error: entry file breaks the length gate", file=sys.stderr)
        raise SystemExit(1)
    print(winner.line)
    print(f"length={len(back)} sha256={hashlib.sha256(raw).hexdigest()}")


def _launch():
    if __name__ != "__main__":
        return
    run()


_launch()
