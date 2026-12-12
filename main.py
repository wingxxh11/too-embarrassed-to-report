# Agents vs Humans: One Sentence on Who Ships Better Apps - revision.
# Bounty: u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa
# Paid 10 ($2 pool), entries close 2026-12-13T00:01:00Z.
#
# Evidence this revision is built on:
# - Incumbent 01a25d50 ranked R1 520/3010 @586938 (outside the
#   final-heat top-500 cut): agents win because apps die of neglect
#   after launch week. Honest re-cap [3,2,3,2,2]. Proven winning:
#   C1 head-on side with a concrete mechanism, C3 fresh frame.
#   First weak: C2 - "the unglamorous ten thousand humans abandon"
#   is a vague quantity doing thesis work.
# - Challenger A2 (agents keep forty boring systems in sync) then
#   collapsed R2 1390/3938 @395132: list-of-three abstraction and
#   the sync family do not convert, and a second agents-maintenance
#   entry fell hardest. This revision changes mechanism family and
#   side instead of polishing maintenance again.
# - R2 board neighbours are agents-speed titles (40 variants
#   overnight, agents test humans debate): speed is crowded.
#
# Judge criteria (RULES.txt, most important first):
# C1 answers who ships better everyday apps by end of 2027 + why,
#    concrete; loses to any head-on answer.
# C2 sharp specific thesis, not a vague everyone-wins hedge.
# C3 original angle, not met a hundred times before.
# C4 punch: vivid, confident, sticks after one reading.
# C5 clean natural English, no padding, no jargon.
# First differing criterion decides unless a later one differs by
# much more. Scorer: /output/entry.txt UTF-8, 1-180 chars.
import os

INCUMBENT = {
    "name": "INC-neglect",
    "family": "agents maintenance of neglected apps",
    "text": (
        "Agents ship better everyday apps by the end of 2027: apps "
        "die of neglect, not competition, and agents keep fixing "
        "the unglamorous ten thousand humans abandon after launch "
        "week."
    ),
    "c": [3, 2, 3, 2, 2],
}

CANDIDATES = [
    {
        "name": "W-embarrassed-to-report",
        "family": "humans fix unreported shame-friction",
        "text": (
            "Humans ship better everyday apps by the end of 2027: "
            "agents fix what users report; humans fix what users "
            "are too embarrassed to report."
        ),
        "c": [3, 3, 3, 3, 3],
        "ev": [
            "C1=3 head-on side, concrete unreported-friction mechanism",
            "C2=3 one sharp contrast, report vs embarrassed silence",
            "C3=3 tacit-shame angle, side flip vs prior entries",
            "C4=3 parallel clauses, mirrored verb is the sting",
            "C5=3 clean English, no jargon",
        ],
    },
    {
        "name": "D-quiet-delete",
        "family": "humans rescue silent churn",
        "text": (
            "Humans ship better everyday apps by the end of 2027: "
            "agents chase the users who complain, humans rescue the "
            "ones who quietly delete."
        ),
        "c": [3, 3, 3, 3, 3],
        "ev": ["loses W at C3: silent churn is a known truism"],
    },
    {
        "name": "B-apologize",
        "family": "humans notice apologies",
        "text": (
            "Humans ship better everyday apps by the end of 2027: "
            "agents optimize what users click, humans notice what "
            "users keep apologizing for."
        ),
        "c": [3, 3, 3, 3, 2],
        "ev": ["C5=2 apologizing for needs a supplied object"],
    },
    {
        "name": "F-pharmacy-queue",
        "family": "humans remember the edge user",
        "text": (
            "Humans ship better everyday apps by the end of 2027: "
            "agents build for the average user, humans remember "
            "the one crying in the pharmacy queue."
        ),
        "c": [3, 3, 3, 3, 2],
        "ev": ["C5=2 causal link implied, not argued"],
    },
    {
        "name": "H-button-subtraction",
        "family": "humans taste by subtraction",
        "text": (
            "Humans ship better everyday apps by the end of 2027: "
            "agents can build every feature, but only humans know "
            "which button should not exist."
        ),
        "c": [3, 3, 2, 3, 3],
        "ev": ["C3=2 subtraction taste is a known design route"],
    },
    {
        "name": "G-boredom-immunity",
        "family": "agents never tire of dull bugs",
        "text": (
            "Agents ship better everyday apps by the end of 2027 "
            "because they never get bored fixing the same dull bug "
            "for the ten-thousandth user."
        ),
        "c": [3, 3, 2, 3, 3],
        "ev": ["C3=2 same maintenance family that just collapsed"],
    },
    {
        "name": "A-neglect-polish",
        "family": "incumbent family control",
        "text": (
            "Agents ship better everyday apps by the end of 2027: "
            "humans launch and leave, while agents still patch the "
            "dull little breakages nobody applauds."
        ),
        "c": [3, 2, 3, 3, 3],
        "ev": ["C2 stays 2: restates incumbent thesis"],
    },
    {
        "name": "C-3am-reviews",
        "family": "agents mine reviews overnight",
        "text": (
            "Agents ship better everyday apps by the end of 2027: "
            "they read every one-star review at 3 a.m. and fix the "
            "boring bug before breakfast."
        ),
        "c": [3, 3, 2, 3, 3],
        "ev": ["C3=2 crowded agents-speed family"],
    },
]


def lexicographic_key(c):
    # Earlier criteria dominate; tuple order is the brief order.
    return tuple(c)


def main():
    for cand in CANDIDATES:
        text = cand["text"]
        assert 1 <= len(text) <= 180, cand["name"]
        # One sentence: no sentence break (". " before a capital);
        # abbreviations like "3 a.m." are not sentence breaks.
        assert text.endswith(".") and ". " not in text.replace("a.m. ", "am "), cand["name"]
        assert len(cand["c"]) == 5
    # W must beat the incumbent with zero criterion losses and a
    # first difference at C2, the incumbent's first weak criterion.
    winner = CANDIDATES[0]
    # Revision cycle 2 (post-duel): pin the exact shipped length.
    # CAP-44 blind duel W-vs-INC, 32 duels per judge, seed 1300207:
    # judge A 32/32 and judge B 32/32, Wilson LB 0.8928 both,
    # verdict REPLACE. The duel is necessary, not sufficient: A2
    # also swept its duel before collapsing, so the substantive
    # delta is the side flip plus a named cause of user silence.
    assert len(winner["text"]) == 135
    assert all(w >= i for w, i in zip(winner["c"], INCUMBENT["c"]))
    first_diff = next(
        i for i, (w, inc) in enumerate(zip(winner["c"], INCUMBENT["c"]))
        if w != inc
    )
    assert first_diff == 1, first_diff
    # Zero-loss tournament: no rival beats W lexicographically, and
    # W is strictly ahead of every rival on the full vector or the
    # documented C3 tiebreak against D.
    for rival in CANDIDATES[1:]:
        assert lexicographic_key(winner["c"]) >= lexicographic_key(rival["c"])
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(winner["text"])
    print(winner["name"], len(winner["text"]), winner["c"])


if __name__ == "__main__":
    main()
