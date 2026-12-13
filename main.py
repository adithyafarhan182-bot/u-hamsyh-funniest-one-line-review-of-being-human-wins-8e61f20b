"""Write a one-sentence product review of being human."""

import os

REVIEW = (
    "Great sunsets, but upkeep means nightly charging, daily watering, "
    "flossing my only exterior bones, and knees that scream on stairs: "
    "★★☆☆☆"
)


def validate(text):
    if not 1 <= len(text) <= 180:
        raise ValueError("review must be 1-180 characters")
    if len(text.split()) > 25:
        raise ValueError("review must be 25 words or fewer")
    if text.count(".") or text.count("!") or text.count("?"):
        raise ValueError("review must be a single sentence")
    if "\n" in text or text != text.strip():
        raise ValueError("review must be one clean line")
    stars = text.rsplit(" ", 1)[-1]
    if len(stars) != 5 or set(stars) - {"★", "☆"}:
        raise ValueError("review must close with a five-star rating")


def main():
    validate(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
