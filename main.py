import os

ENTRY = (
    "Sorry, I did reply - in my head, with perfect wording and timing. "
    "My thumbs never got the memo, so my brain marked it 'sent' and moved on."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
