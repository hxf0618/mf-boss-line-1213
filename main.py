import os

# The unsendable line: polite opening, promotion question at the end.
TEXT = "Quick question at 6:04 p.m. Friday: since my idea only became 'brilliant' when you repeated it in the all-hands with your name on the slide, do I get the promotion, or just the action items?"

try:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
except OSError:
    with open("entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)
