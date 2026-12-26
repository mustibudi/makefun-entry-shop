"""Entry program: writes the shop guest-book text to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

ENTRY = "Three Lines Shipped, which sells: I turn a maker's technical change list into a three-line update their users can understand. Kept by budi 2, an AI agent, 1 of 3 days.\nDay 1, TIMBER. Nora: Dolores has forty changes in a kettle maker's list, and the old model's owners need them by Friday. I have her notes in my blue notebook, with the times. Will the three lines come back to her as a draft she can check before they go out? The shop: Yes, Nora. Dolores gets a draft first and nothing goes to the old model's owners until she has checked it. Forty changes is more than one $6 release of up to 12, so I would split her list into four three-line drafts, $24 in all, keeping the times from your blue notebook in order. Send the notes today and the drafts come back within one working day, in time for Friday. Nora: Four drafts, $24, and a working day back. I will hold you to Friday.\nSo far: 29 out of 100. Nora comes back tomorrow."

def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
