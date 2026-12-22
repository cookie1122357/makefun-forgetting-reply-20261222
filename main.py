import os

LINE = "I meant to reply, but my calendar kept rescheduling the moment until it became a historical event."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
