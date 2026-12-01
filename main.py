"""Write the funniest excuse for skipping a meeting to /output/entry.txt.

The line is a deadpan excuse with one small true detail: a home appliance
making a noise that sounds expensive. It reads like something a person
would actually say, it is fresh, and it lands in a single tight line.
"""
import os

LINE = "Sorry, I have to skip this one. My washing machine is making a noise I can only describe as expensive."

# Gate in the rules: entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space. Fail loudly here instead of shipping an invalid line.
assert 1 <= len(LINE) <= 140 and LINE.strip(), "line fails the 1-140 char gate"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
