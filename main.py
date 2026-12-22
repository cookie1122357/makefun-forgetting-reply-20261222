import os

# v1 draft: brain-marked-as-read gag; serviceable but generic.
LINE = "Sorry, my brain marked your message as read, replied with great confidence, and then retired without telling me."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
