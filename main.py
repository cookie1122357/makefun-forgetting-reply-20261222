import os

# v2: telepathy/ticket twist is fresher and more specific than the memory gag;
# the phone closing the ticket lands the excuse in one concrete image.
LINE = "Sorry, I replied so thoroughly in my head that my phone assumed you'd received it and closed the ticket."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
