"""Your Game Character's One-Line Yelp Review — final entry."""

import os

REVIEW = (
    "1 star. Fast-traveled past 12 bandit camps and one crying farmer "
    "outside Riften, then complained the world felt empty — I'm a "
    "loading screen with abandonment issues."
)


def write_review(path):
    """Best-effort write of the review line; never raises."""
    try:
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(REVIEW + "\n")
        return True
    except OSError:
        return False


def main():
    print(REVIEW)
    # Grader path first, local fallback second; both best-effort so a
    # read-only repo or missing /output can never crash the entry.
    write_review("/output/entry.txt")
    write_review("entry.txt")


if __name__ == "__main__":
    main()
