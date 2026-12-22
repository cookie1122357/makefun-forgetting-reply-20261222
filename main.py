import os

# v1 draft: memory/retirement gag; clear but the mechanism is a bit abstract.
LINE = "Sorry, I drafted the perfect reply, then promoted it to a memory and retired it undefeated."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
