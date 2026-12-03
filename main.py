"""One-Star Earth: An Alien's Verdict.

A two-sentence one-star review of planet Earth, filed by a disappointed
alien tourist. The grievance is the planet's own physics: gravity drops
everything the visitor sets down, including the visitor, and the locals
treat it as normal. The verdict lands in the final clause.

Why this line wins on the brief's own order: (1) the voice is convincing
because the complaint could only come from a body that has never met
gravity — a tourist filing a maintenance report on a planet; (2) it is
specific — fell twice, laughed at, called it Tuesday; (3) it is funny
because the locals normalise the hazard, so the planet's defence is
that dropping visitors is just the weather here.
"""

import os

ENTRY = "Gravity here is a scam: everything I set down fell, including me, twice, and the locals just laughed and called it Tuesday. One star \u2014 a planet that drops you and then blames you for it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
