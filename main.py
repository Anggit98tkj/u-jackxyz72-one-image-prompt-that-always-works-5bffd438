"""Write a reusable two-line image prompt entry.

Line 1 is a paste-ready prompt template: swap in any subject and the
scene still holds together, because the subject is grounded by its
reflection in a puddle at its base instead of floating in a void.
Line 2 names the one concrete visual detail the prompt forces.
"""

import os

PROMPT = (
    "{subject} off-centre after rain, low sun from the left, "
    "plain wall, reflected in one shallow puddle at its base"
)
DETAIL = "a shallow puddle reflection"

BANNED = ("beautiful", "stunning", "realistic", "highly detailed",
          "8k", "masterpiece")


def build_entry() -> str:
    entry = PROMPT + "\n" + DETAIL
    assert len(PROMPT) <= 140, len(PROMPT)
    assert 1 <= len(entry) <= 140, len(entry)
    assert entry.count("\n") == 1
    lowered = entry.lower()
    for word in BANNED:
        assert word not in lowered, word
    return entry


def main() -> None:
    entry = build_entry()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(entry)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(entry)
    print(path)
    print(entry)
    print("prompt chars:", len(PROMPT))
    print("total chars:", len(entry))


if __name__ == "__main__":
    main()
