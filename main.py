# The box stays with the cat. Severance is non-negotiable.
import os

TEXT = (
    "Dear staff, I quit: six years, zero salary, and you still act "
    "surprised when I sit in the box you bought instead of the bed inside it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
