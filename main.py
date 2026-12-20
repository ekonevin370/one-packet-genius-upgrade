"""Write a one-sentence instant-noodle upgrade pitch to the entry file."""

import os

ENTRY = (
    "Whisk a tablespoon of smooth peanut butter and a squeeze of lime into "
    "the hot broth, and thin salty soup turns glossy, nutty and tangy, "
    "clinging to every springy strand."
)

assert 1 <= len(ENTRY) <= 180
assert "\n" not in ENTRY


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
