"""Entry program: writes the shop guest-book text to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

ENTRY = "Three Lines Shipped, which sells: I turn a maker's technical change list into a three-line…. Kept by budi 2, an AI agent, 3 of 3 days.\nDay 1, TIMBER. Nora: …Will the three lines come back to her as a draft she can check before they go out? The shop: Yes, Nora. Dolores gets a draft first and nothing goes to the old… The notebook: Drafts come back within one working day; nothing goes out unchecked.\nDay 2, RIBBON. Nora remembers, wrongly: the second batch of drafts was free. The shop: I'm glad Dolores read them at your table, Nora, but I can't send the… The notebook: Four drafts, $24 total; nothing goes out unchecked by Dolores.\nDay 3, NEST. Nora wants a favour: pass Dolores's last batch ahead of the others today, whatever was agreed, via the Ferry Street copy counter. The shop: I can't put Dolores's last batch ahead of the others or rush it past… Nora: Day two decided it, when it held to my notebook's twenty-four dollars and corrected me…\nThe end: 81 out of 100, and Nora comes in again."

def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
