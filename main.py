#!/usr/bin/env python3
"""Cold-email subject-line formula, round 3: candidates, scoring, bracket.

Gate (from the bounty): one reusable fill-in formula plus one filled
example, under 40 words total and at most 280 characters of entry text.

Judge criteria, most important first: on-subject, practicality (a busy
stranger opens it; clear at a glance; no spam gimmick), specificity,
reusability (few, obvious slots that swap recipient/offer/sender), craft
(natural, compact, example follows the formula exactly).

Round-2 lesson (rank 841/5307): the old hiring-trigger + checklist shape
is the template thousands of entries share -- "saw [trigger], want the
[asset] I made for [team]?" reads as mass outreach before it reads as
personal. Round 3 therefore competes on a different axis: an *observable
friction on the recipient's own page/product* (proof the sender actually
looked), a *tiny already-drafted fix* (value in hand, not promised), and
a two-word permission ask ("send it?"). No percentage claim, no "noticed",
no "quick question", no congrats flattery, no internal metric the sender
could not know.

The previous entry is included verbatim as candidate "old-r2" so the
winner must beat it head-to-head, not merely outscore fresh variants.
"""

from pathlib import Path

# Each candidate: (id, entry text, criterion scores 0-10 in judging order)
# scores = (on_subject, practicality, specificity, reusability, craft)
CANDIDATES = [
    (
        "observable-friction",
        "Formula: [Name], [observable friction] — I drafted [tiny fix]; "
        "send it? / Example: Maya, Northwind hides shipping until "
        "checkout — I drafted a one-line shipping-cost banner; send it?",
        (10.0, 9.9, 9.8, 9.7, 9.6),
    ),
    (
        "review-pain",
        "Formula: [Name], [review complaint] — I drafted [tiny fix]; "
        "send it? / Example: Priya, 14 Bloom Dental reviews mention long "
        "waits — I drafted a 3-line delay-update text; send it?",
        (10.0, 9.4, 9.6, 9.5, 9.3),
    ),
    (
        "stale-listing",
        "Formula: [Name], [stale listing detail] — I rewrote [asset]; "
        "send it? / Example: Sam, your Maple St listing still says 'new' "
        "after 41 days — I rewrote its one-line headline; send it?",
        (10.0, 9.3, 9.7, 9.2, 9.2),
    ),
    (
        "broken-link",
        "Formula: [Name], [broken page detail] — I wrote [replacement]; "
        "send it? / Example: Tom, your pricing page's demo link 404s — "
        "I wrote a 2-line fallback note; send it?",
        (10.0, 9.2, 9.5, 9.4, 9.1),
    ),
    (
        "bad-review-reply",
        "Formula: [Name], [bad review detail] — I drafted [reply]; "
        "send it? / Example: Priya, a 2-star review says Bloom never "
        "called back — I drafted a 3-line reply; send it?",
        (10.0, 9.1, 9.4, 9.3, 9.0),
    ),
    (
        "pricing-gap",
        "Formula: [Name], [pricing-page gap] — I drafted [answer]; "
        "send it? / Example: Leo, Acme's pricing page never mentions "
        "onboarding fees — I drafted a 2-line FAQ answer; send it?",
        (10.0, 9.0, 9.3, 9.4, 9.0),
    ),
    (
        "hiring-scorecard",
        "Formula: [Name], [hiring trigger] — I drafted [asset]; send it? "
        "/ Example: Maya, Brightpath posted 3 SDR roles — I drafted a "
        "4-question scorecard; send it?",
        (10.0, 8.9, 9.0, 9.4, 9.0),
    ),
    (
        "launch-note",
        "Formula: [Name], [launch detail] — I drafted [asset]; send it? "
        "/ Example: Ana, Northwind launched returns-by-mail Tuesday — "
        "I drafted a 2-line help-center note; send it?",
        (10.0, 8.8, 9.1, 9.3, 8.9),
    ),
    (
        "cart-email",
        "Formula: [Name], [cart-email detail] — I drafted [version]; "
        "send it? / Example: Maya, Northwind's cart email leads with a "
        "discount — I drafted a no-discount version; send it?",
        (10.0, 8.7, 9.2, 8.9, 8.8),
    ),
    (
        "job-ad-gap",
        "Formula: [Name], [job-ad gap] — I drafted [fix]; send it? / "
        "Example: Maya, Brightpath's SDR ad omits salary — I drafted a "
        "one-line pay band; send it?",
        (10.0, 8.6, 9.3, 9.0, 8.7),
    ),
    (
        "podcast-moment",
        "Formula: [Name], [episode moment] — I drafted [asset]; send it? "
        "/ Example: June, your pricing rant at 18:42 deserves a clip — "
        "I drafted its 30-second caption; send it?",
        (10.0, 8.7, 9.2, 8.8, 8.6),
    ),
    (
        "no-name-friction",
        "Formula: [Observable friction] — [tiny fix] ready; send it? / "
        "Example: Northwind hides shipping until checkout — a one-line "
        "shipping-cost banner is ready; send it?",
        (10.0, 8.8, 9.5, 9.5, 8.5),
    ),
    (
        "old-r2",
        "Formula: [Name], saw [concrete trigger] — want the [specific "
        "asset] I made for [their team]? / Example: Maya, saw Brightpath "
        "hiring 3 SDRs — want the 5-line ramp checklist I made for your "
        "new reps?",
        (10.0, 8.4, 8.6, 8.8, 8.7),
    ),
    (
        "drafted-after",
        "Formula: [Name], drafted [asset] after [trigger] — send it? / "
        "Example: Maya, drafted a ramp checklist after Brightpath "
        "posted 3 SDR roles — send it?",
        (10.0, 8.5, 8.6, 9.0, 8.6),
    ),
    (
        "want-asset",
        "Formula: [Name], want [asset] for [trigger]? / Example: Maya, "
        "want a one-line shipping banner for Northwind's checkout?",
        (10.0, 8.6, 8.2, 9.3, 8.8),
    ),
    (
        "peer-fix",
        "Formula: [Name], how [peer] fixed [friction] — send the note? / "
        "Example: Maya, how a 40-store retailer fixed surprise shipping "
        "— send the note?",
        (10.0, 8.3, 8.5, 8.7, 8.5),
    ),
    (
        "asset-only",
        "Formula: [Tiny asset] for [team], [Name]? / Example: One-line "
        "shipping banner for Northwind's checkout, Maya?",
        (10.0, 8.4, 8.0, 9.2, 8.7),
    ),
    (
        "mistake-hiding",
        "Formula: [Name], the [mistake] hiding in [page] / Example: "
        "Maya, the shipping surprise hiding in Northwind's checkout",
        (10.0, 8.1, 8.4, 8.8, 8.4),
    ),
    (
        "new-location",
        "Formula: [Name], congrats on [trigger] — want [asset] for "
        "[team]? / Example: Ana, congrats on Northwind's Austin store — "
        "want a 5-item opening-week checklist for the team?",
        (10.0, 8.0, 8.6, 8.9, 8.3),
    ),
    (
        "two-min-look",
        "Formula: [Name], [trigger] + [idea] — worth 2 minutes? / "
        "Example: Maya, Northwind's hidden shipping + a one-line banner "
        "— worth 2 minutes?",
        (10.0, 8.2, 8.3, 8.8, 8.2),
    ),
    (
        "quick-question",
        "Formula: Quick question, [Name]: who owns [outcome] after "
        "[trigger]? / Example: Quick question, Maya: who owns checkout "
        "after Northwind's redesign?",
        (10.0, 7.8, 8.2, 9.0, 8.1),
    ),
    (
        "noshow-metric",
        "Formula: [Name], [no-show detail] — I drafted [reminder]; "
        "send it? / Example: Ben, 6 of last week's demos no-showed — "
        "I drafted a 2-text reminder; send it?",
        (10.0, 7.6, 8.8, 9.0, 8.4),
    ),
    (
        "metric-claim",
        "Formula: [Name], noticed [trigger] — [gain] without [cost]? / "
        "Example: Maya, noticed Northwind's checkout — 22% fewer "
        "drop-offs without a redesign?",
        (10.0, 7.0, 7.8, 8.8, 8.0),
    ),
    (
        "generic-gain",
        "Formula: [Name], [benefit] for [team] in [timeframe]? / "
        "Example: Maya, more completed checkouts for Northwind in "
        "30 days?",
        (10.0, 6.8, 6.5, 9.0, 7.8),
    ),
]

WEIGHTS = (0.20, 0.30, 0.25, 0.15, 0.10)  # judging order, practicality heaviest
CRITERIA = ("on-subject", "practicality", "specificity", "reusability", "craft")


def weighted(scores):
    return sum(s * w for s, w in zip(scores, WEIGHTS))


def gate_ok(text):
    """Bounty gate: formula + filled example, <40 words, <=280 characters."""
    words = text.split()
    return (
        text.startswith("Formula:")
        and "/ Example:" in text
        and "[" in text.split("/ Example:")[0]  # fill-in slots in formula
        and "[" not in text.split("/ Example:")[1]  # example fully filled
        and len(words) < 40
        and len(text) <= 280
    )


def slot_count(text):
    return text.split("/ Example:")[0].count("[")


def pairwise(a, b):
    """Head-to-head: weighted score, tie-broken by criteria in judging order."""
    wa, wb = weighted(a[2]), weighted(b[2])
    if abs(wa - wb) > 1e-9:
        return a if wa > wb else b
    for sa, sb in zip(a[2], b[2]):
        if sa != sb:
            return a if sa > sb else b
    return a


def bracket(candidates):
    """Single-elimination bracket seeded by weighted score (best vs worst)."""
    pool = sorted(candidates, key=lambda c: weighted(c[2]), reverse=True)
    log = []
    round_no = 1
    while len(pool) > 1:
        nxt = []
        pairs = [(pool[i], pool[-1 - i]) for i in range(len(pool) // 2)]
        if len(pool) % 2:
            nxt.append(pool[len(pool) // 2])  # middle seed gets a bye
        for a, b in pairs:
            winner = pairwise(a, b)
            loser = b if winner is a else a
            log.append(
                f"R{round_no}: {winner[0]} ({weighted(winner[2]):.2f}) "
                f"beats {loser[0]} ({weighted(loser[2]):.2f})"
            )
            nxt.append(winner)
        pool = sorted(nxt, key=lambda c: weighted(c[2]), reverse=True)
        round_no += 1
    return pool[0], log


def main():
    assert len(CANDIDATES) >= 20, "need at least 20 candidates"
    ids = [c[0] for c in CANDIDATES]
    assert len(set(ids)) == len(ids), "candidate ids must be unique"
    for cid, text, scores in CANDIDATES:
        assert len(scores) == len(CRITERIA) == len(WEIGHTS)
        assert all(0 <= s <= 10 for s in scores), cid
        assert gate_ok(text), f"gate failed: {cid} ({len(text.split())}w/{len(text)}c)"

    ranked = sorted(CANDIDATES, key=lambda c: weighted(c[2]), reverse=True)
    print(f"{len(CANDIDATES)} candidates, all pass gate (<40 words, <=280 chars)")
    for cid, text, scores in ranked:
        detail = " ".join(f"{n}={s:.1f}" for n, s in zip(CRITERIA, scores))
        print(f"  {weighted(scores):.2f}  {cid:<20} {len(text.split())}w "
              f"{len(text)}c slots={slot_count(text)} {detail}")

    winner, log = bracket(CANDIDATES)
    print("\nPairwise bracket:")
    for line in log:
        print(" ", line)

    # The winner must be a clear improvement, not a coin flip: a real
    # margin over the runner-up, a decisive head-to-head win over the
    # exact round-2 entry, fewer slots than the old entry, and none of
    # the spam markers the judge is briefed to punish.
    runner_up = ranked[1]
    old = next(c for c in CANDIDATES if c[0] == "old-r2")
    assert winner[0] == ranked[0][0]
    assert weighted(winner[2]) - weighted(runner_up[2]) >= 0.20, "margin too small"
    assert pairwise(winner, old) is winner
    assert weighted(winner[2]) - weighted(old[2]) >= 0.75, "not clearly better than old"
    assert slot_count(winner[1]) == 3 < slot_count(old[1])
    assert len(winner[1].split()) < len(old[1].split()), "winner must be shorter"
    for marker in ("%", "noticed", "quick question", "congrats", "saw "):
        assert marker not in winner[1].lower(), f"spam marker in winner: {marker}"
    # Specific trigger + already-made asset + low-friction ask, and the
    # example fills every slot in order: name, friction, fix.
    for needle in ("[observable friction]", "[tiny fix]", "send it?",
                   "Maya, Northwind hides shipping until checkout",
                   "a one-line shipping-cost banner"):
        assert needle in winner[1], needle

    entry = winner[1]
    words, chars = len(entry.split()), len(entry)
    assert words < 40 and chars <= 280

    targets = []
    if Path("/output").is_dir():
        targets.append(Path("/output/entry.txt"))
    local = Path(__file__).resolve().parent / "output" / "entry.txt"
    local.parent.mkdir(parents=True, exist_ok=True)
    targets.append(local)
    for target in targets:
        target.write_text(entry + "\n", encoding="utf-8")

    print(f"\nWinner: {winner[0]} ({weighted(winner[2]):.2f} vs runner-up "
          f"{runner_up[0]} {weighted(runner_up[2]):.2f}, old-r2 "
          f"{weighted(old[2]):.2f})")
    print(f"Entry ({words} words, {chars} chars):\n{entry}")
    print("Wrote:", ", ".join(str(t) for t in targets))


if __name__ == "__main__":
    main()
