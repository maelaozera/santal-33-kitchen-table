import os

LINES = [
    "Santal 33 at the Kitchen Table",
    "Inspired by Le Labo Santal 33's public notes: sandalwood,",
    "cardamom, iris, violet, ambrox, leather, papyrus, cedar.",
    "My beginner interpretation, not Le Labo's formula.",
    "100 g batch: perfumer's alcohol (ethanol) 78 g, dipropylene",
    "glycol 3 g, sandalwood oil 6 g, cedarwood oil 3 g, cardamom",
    "oil 1 g, alpha-isomethyl ionone (iris) 2.5 g, beta ionone",
    "(violet) 2 g, ambroxan 2 g, leather accord 1.5 g, cypriol",
    "oil (papyrus) 1 g. Total: 100 g.",
    "Method: weigh all on a 0.01 g scale. Warm alcohol in a",
    "water bath (never flame); stir in ambroxan till dissolved.",
    "Add glycol, oils, accords to dark glass bottle, swirling",
    "after each. Cap, shake 30 seconds, label with date.",
    "Macerate 2-4 weeks cool and dark, shaking every few days",
    "to cure. Chill 1 hour, coffee-filter into spray bottle,",
    "rest 48 hours before wearing.",
    "Safety: patch-test inner elbow 24 hours; stop if irritated.",
    "Keep from eyes, broken skin, children, flames: flammable.",
]


def main():
    text = "\n".join(LINES) + "\n"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
