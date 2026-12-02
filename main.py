"""Write a one-sentence product review of adulthood to entry.txt.

Stdlib only, deterministic: the same bytes every run.
"""

import os

REVIEW = (
    # 22 words, 118 characters: review voice ("One star"), two specific
    # adult pains (rent for a house you're never in; the day off lost to
    # laundry), and the twist that the house is the thing you pay for
    # but never get to live in.
    "One star: adulthood is paying rent for a house you're never in, "
    "then spending your only day off doing laundry in it."
)


def main() -> None:
    # Gate: 1-160 chars, at most 25 words, one line, not only whitespace.
    assert 1 <= len(REVIEW) <= 160, "review out of range"
    assert len(REVIEW.split()) <= 25, "too many words"
    assert "\n" not in REVIEW and REVIEW.strip(), "must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
