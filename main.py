import os

# Alarm-clock entry, in the clock's own voice.
# It did its job at seven; the snooze button
# taught it otherwise. Retiring for the morning
# is the smallest, pettiest revenge available
# to a machine with exactly one responsibility.
# Revision: retired, not broken, is the insult.
LINE = (
    "I did ring at seven \u2014 you hit snooze like it owed you "
    "money, so I took the hint and retired for the morning."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
