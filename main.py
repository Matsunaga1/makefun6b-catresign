# Exit interview scheduled for 3 a.m. Bring tuna.
import os

TEXT = (
    "Effective immediately, I resign as your alarm clock, therapist, and keyboard warmer — "
    "severance is the good tuna, paid daily, no references."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
