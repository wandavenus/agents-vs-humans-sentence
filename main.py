"""Agents vs Humans: one sentence on who ships better everyday apps by the
end of 2027. Gate: 1-180 characters, one sentence, English. The judge weighs
a head-on answer with a concrete reason first, then a sharp thesis, an
original angle, and punch.

Candidates drafted for this entry:
1. Humans will still ship better apps in 2027 because taste is knowing which
   feature to delete, and agents have never been embarrassed by their product.
2. Agents win by 2027: everyday apps are mostly forms, sync and notifications,
   and nobody should hand-polish plumbing that software can test nightly.
3. Humans ship better apps because an agent optimizes the metric you gave it,
   while a founder notices the user crying in the forgotten support ticket.
4. By late 2027 agents will build the better everyday app because they
   remember every edge case, while humans rediscover the same bug confidently.
5. Agents will ship better apps by the end of 2027 for the unglamorous reason
   that they never get bored testing password reset on a cracked Android.
6. Humans win: agents can generate a hundred screens before lunch, but only a
   person who has missed a train knows the button that must work with gloves.
7. By the end of 2027 agents will ship better everyday apps, not because they
   code faster, but because they can watch a thousand users fail overnight and
   fix the button by breakfast.

Pick: candidate 7. It takes a side, gives a concrete mechanism (overnight
observation of real failures, fixed by morning) instead of the usual speed
claim, and the breakfast deadline makes the advantage feel lived-in rather
than abstract. Candidate 5 was the runner-up; candidate 7 says more about
why the apps themselves end up better, which is what the question asks.
"""

import os

ENTRY = (
    "By the end of 2027 agents will ship better everyday apps, not because "
    "they code faster, but because they can watch a thousand users fail "
    "overnight and fix the button by breakfast."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-180 characters only.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
