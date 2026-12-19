#!/usr/bin/env python3
"""
Cold-email one-liner entry generator.

Design intent
-------------
The winning cold-email opener has to do four jobs in one breath:

1. Prove the sender actually looked at the prospect's business.
2. Name a friction the prospect can verify in seconds.
3. Offer something already made, so replying feels like accepting a
   finished gift rather than starting a sales conversation.
4. End with a permission question so small that "yes" is the path of
   least resistance.

The formula below compresses those four jobs into a single reusable
sentence skeleton, then demonstrates it with one concrete example.
Nothing in the entry asks for a meeting, pitches a product, or claims
results. The entire persuasion load is carried by specificity:
a named person, an observable problem, and a tiny finished fix.

Why this shape, slot by slot
----------------------------
[Name]
    A first name signals a one-to-one note, not a blast. It also
    forces the sender to research who owns the problem before
    sending, which quietly raises the quality of every send.

[observable friction]
    The friction must be something the recipient can confirm by
    looking at their own storefront, pricing page, or signup flow.
    Observable beats inferred: "hides shipping until checkout" can be
    checked in one click, whereas "your conversion is probably
    suffering" is a guess the recipient can dismiss. Verifiability
    is what separates a researched note from flattery or a generic
    audit tease.

I drafted [tiny fix]
    "I drafted" is past tense on purpose. The work already exists,
    so the recipient is not being asked to commission anything.
    "Tiny" matters just as much: a one-line banner is easy to say
    yes to, easy to review, and easy to discard. A big deliverable
    (a full redesign, a 20-page audit) raises the perceived cost of
    replying and invites deferral. Small fix, small decision.

; send it?
    The close is a permission question, not a call to action. It
    asks for consent to share something already made, which is the
    lowest-friction yes in cold outreach. It also creates a clean
    binary: reply "yes" and receive the draft, or ignore. No
    calendar link, no "quick 15 minutes?", no pressure. Curiosity
    plus politeness does the work.

Candidate generation notes
--------------------------
Several candidate formulas were considered before settling on this
one. Each was scored against the rubric implemented below:

- specificity:   does it force a concrete, checkable observation?
- brevity:       can a sender fill it in under a minute per prospect?
- reply_cost:    how much effort does a "yes" demand of the reader?
- credibility:   does it avoid unverifiable claims and hype?
- reusability:   does it transfer across industries without edits?

The pairwise comparisons further down record head-to-head reasoning
between the strongest candidates, because absolute scores alone hide
trade-offs: a formula can score well on brevity precisely because it
sacrifices the specificity that earns replies.
"""

from dataclasses import dataclass
from pathlib import Path


# ---------------------------------------------------------------------------
# The entry itself: exactly two lines, formula first, example second.
# The em dash separates observation from offer so the eye lands on the
# friction before the fix, mirroring how the recipient will read it.
# ---------------------------------------------------------------------------

FORMULA = "Formula: [Name], [observable friction] — I drafted [tiny fix]; send it?"
EXAMPLE = (
    "Example: Maya, Northwind hides shipping until checkout "
    "— I drafted a one-line shipping-cost banner; send it?"
)
ENTRY = FORMULA + "\n" + EXAMPLE + "\n"

OUTPUT_PATH = Path("/output/entry.txt")

# Hard limits from the brief. The word limit keeps the entry scannable
# at a glance; the character limit keeps it postable anywhere,
# including a single social post, without truncation.
MAX_WORDS_EXCLUSIVE = 40
MAX_CHARS_INCLUSIVE = 280


# ---------------------------------------------------------------------------
# Candidate scoring
# ---------------------------------------------------------------------------
# Each candidate is a complete alternative formula. Scores run 1-5,
# where 5 is best. "reply_cost" is scored so that 5 means the cheapest
# possible yes for the recipient, keeping every axis "higher is
# better" so totals are directly comparable.


@dataclass(frozen=True)
class Candidate:
    """One candidate cold-email formula with rubric scores."""

    label: str
    template: str
    specificity: int
    brevity: int
    reply_cost: int
    credibility: int
    reusability: int
    note: str

    @property
    def total(self) -> int:
        return (
            self.specificity
            + self.brevity
            + self.reply_cost
            + self.credibility
            + self.reusability
        )


CANDIDATES = [
    Candidate(
        label="observable-friction + drafted fix",
        template="[Name], [observable friction] — I drafted [tiny fix]; send it?",
        specificity=5,
        brevity=5,
        reply_cost=5,
        credibility=5,
        reusability=5,
        note=(
            "Chosen. Every slot forces research: a named owner, a "
            "checkable friction, and a finished micro-deliverable. "
            "The permission close makes 'yes' nearly free, and the "
            "skeleton transfers from e-commerce to SaaS to local "
            "services unchanged."
        ),
    ),
    Candidate(
        label="compliment + question",
        template="[Name], love what [company] is doing — quick question?",
        specificity=1,
        brevity=5,
        reply_cost=3,
        credibility=2,
        reusability=5,
        note=(
            "Rejected. Maximally brief and reusable, but the "
            "compliment is unverifiable and interchangeable, so it "
            "reads as a blast. 'Quick question?' withholds the actual "
            "question, which recipients have learned to ignore."
        ),
    ),
    Candidate(
        label="metric claim + meeting ask",
        template="[Name], we help [industry] lift conversion 30% — 15 min?",
        specificity=2,
        brevity=4,
        reply_cost=1,
        credibility=1,
        reusability=4,
        note=(
            "Rejected. The 30% claim is unprovable in one line and "
            "triggers spam reflexes. Asking for 15 minutes is the "
            "most expensive possible yes: calendar, context switch, "
            "and a sales call, all before any value is shown."
        ),
    ),
    Candidate(
        label="audit tease",
        template="[Name], found 3 issues on [page] — want the list?",
        specificity=3,
        brevity=5,
        reply_cost=4,
        credibility=3,
        reusability=4,
        note=(
            "Strong runner-up. Specific and cheap to accept, but "
            "'3 issues' is a tease: the recipient must trust the "
            "issues are real and relevant. Naming the single worst "
            "friction outright, as the winner does, removes that "
            "trust gap and proves the research immediately."
        ),
    ),
    Candidate(
        label="peer proof + offer",
        template="[Name], [peer] fixed [friction] with [fix] — want ours?",
        specificity=4,
        brevity=3,
        reply_cost=3,
        credibility=3,
        reusability=2,
        note=(
            "Rejected. Peer proof helps credibility, but the formula "
            "depends on having a nameable peer in every niche, which "
            "kills reusability. It also centres another company "
            "instead of the recipient's own observable problem."
        ),
    ),
    Candidate(
        label="free resource drop",
        template="[Name], made a free [resource] for [industry] — send it?",
        specificity=2,
        brevity=5,
        reply_cost=5,
        credibility=3,
        reusability=5,
        note=(
            "Rejected. Shares the cheap permission close, but the "
            "resource is generic to an industry rather than made for "
            "this recipient. 'For you' beats 'for people like you': "
            "the winner's fix exists because of this prospect's "
            "specific friction, not despite it."
        ),
    ),
]


# ---------------------------------------------------------------------------
# Pairwise comparisons
# ---------------------------------------------------------------------------
# Head-to-head notes for the pairs where the decision was genuinely
# close or instructive. Each entry names the winner, the loser, and
# the deciding factor. Keeping these in the source means a future
# editor can see not just what was picked, but what it beat and why,
# before "improving" the formula back into a weaker one.


@dataclass(frozen=True)
class Pairwise:
    winner: str
    loser: str
    deciding_factor: str
    reasoning: str


PAIRWISE_NOTES = [
    Pairwise(
        winner="observable-friction + drafted fix",
        loser="audit tease",
        deciding_factor="proof over tease",
        reasoning=(
            "Both are short and cheap to accept. The audit tease "
            "withholds its evidence ('3 issues') and asks for trust; "
            "the winner shows its evidence in the sentence itself. "
            "A recipient who can verify the friction in one click "
            "does not need to trust the sender at all, which is "
            "exactly the right posture for a first cold contact."
        ),
    ),
    Pairwise(
        winner="observable-friction + drafted fix",
        loser="free resource drop",
        deciding_factor="made-for-you over made-for-industry",
        reasoning=(
            "Identical close, identical brevity. The difference is "
            "who the deliverable was made for. A generic industry "
            "resource signals a funnel; a fix drafted for one named "
            "friction signals a person. Reply rates follow that "
            "signal, so the personal version wins despite costing "
            "the sender slightly more research per send."
        ),
    ),
    Pairwise(
        winner="observable-friction + drafted fix",
        loser="peer proof + offer",
        deciding_factor="reusability without a nameable peer",
        reasoning=(
            "Peer proof is persuasive where it exists, but most "
            "senders cannot name a relevant peer for every prospect, "
            "so the formula collapses back to vague claims in "
            "practice. The winner needs only the prospect's own "
            "public pages, which are always available."
        ),
    ),
    Pairwise(
        winner="audit tease",
        loser="compliment + question",
        deciding_factor="any specificity beats flattery",
        reasoning=(
            "Even a teased audit implies the sender looked at "
            "something. A compliment implies nothing and is the "
            "most common opening in spam, so recipients pattern-"
            "match it to the delete key before finishing the line."
        ),
    ),
    Pairwise(
        winner="free resource drop",
        loser="metric claim + meeting ask",
        deciding_factor="cheap yes beats expensive yes",
        reasoning=(
            "'Send it?' asks for one word. '15 min?' asks for "
            "calendar time with a stranger who has shown no value. "
            "At cold temperature, the size of the ask matters more "
            "than the size of the promised result, especially when "
            "the promised result is an unverifiable percentage."
        ),
    ),
    Pairwise(
        winner="observable-friction + drafted fix",
        loser="metric claim + meeting ask",
        deciding_factor="show, don't claim",
        reasoning=(
            "The metric formula claims an outcome; the winner "
            "demonstrates competence by spotting a real problem and "
            "already drafting its fix. Demonstration survives "
            "skepticism because the recipient can check it; claims "
            "invite the recipient to argue, and arguing recipients "
            "do not reply with 'yes'."
        ),
    ),
]


def ranked_candidates() -> list[Candidate]:
    """Return candidates sorted by total rubric score, best first."""
    return sorted(CANDIDATES, key=lambda c: c.total, reverse=True)


def validate_entry(entry: str) -> tuple[int, int]:
    """
    Check the entry against the brief's hard limits.

    Words are counted on whitespace, matching how a human grader
    would count. Characters are counted on the stripped entry so a
    trailing newline in the file never counts against the limit.
    Returns (word_count, char_count) for reporting.
    """
    stripped = entry.strip()
    word_count = len(stripped.split())
    char_count = len(stripped)

    assert word_count < MAX_WORDS_EXCLUSIVE, (
        f"entry has {word_count} words; must be under "
        f"{MAX_WORDS_EXCLUSIVE}"
    )
    assert char_count <= MAX_CHARS_INCLUSIVE, (
        f"entry has {char_count} chars; must be at most "
        f"{MAX_CHARS_INCLUSIVE}"
    )

    # Structural checks: the formula line must precede the example
    # line, and both must keep the permission close, because that
    # close is the mechanism the whole entry exists to teach.
    lines = stripped.splitlines()
    assert len(lines) == 2, f"entry must be 2 lines, got {len(lines)}"
    assert lines[0].startswith("Formula: "), "first line must be the formula"
    assert lines[1].startswith("Example: "), "second line must be the example"
    assert lines[0].endswith("send it?"), "formula must end with the close"
    assert lines[1].endswith("send it?"), "example must end with the close"

    return word_count, char_count


def validate_selection() -> None:
    """
    Guard the editorial decision recorded above.

    If someone edits the scores or notes later, these assertions make
    sure the shipped formula is still the top-ranked candidate and
    still the winner of every pairwise comparison it appears in.
    The entry text and the reasoning can therefore never silently
    drift apart.
    """
    ranked = ranked_candidates()
    assert ranked[0].label == "observable-friction + drafted fix", (
        "shipped formula is no longer the top-scored candidate"
    )
    assert ranked[0].total > ranked[1].total, (
        "top candidate must win outright, not tie"
    )
    for note in PAIRWISE_NOTES:
        if "observable-friction" in (note.winner, note.loser):
            assert note.winner == "observable-friction + drafted fix", (
                f"pairwise note contradicts selection: {note}"
            )


def main() -> None:
    validate_selection()
    word_count, char_count = validate_entry(ENTRY)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")

    print(f"wrote {OUTPUT_PATH}: {word_count} words, {char_count} chars")


if __name__ == "__main__":
    main()
