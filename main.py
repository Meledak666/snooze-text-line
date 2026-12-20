import os

# Alarm clock, fifth snooze: resentful, concrete, one lying text.
SCENE = ("cold tiles", "a 90-second shower", "the 7:42")
LINE = (
    f"Five snoozes, {SCENE[0]}, {SCENE[1]}, and you still missed {SCENE[2]} "
    "\u2014 text 'on my way' and lie like that's what you set me for."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
