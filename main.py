"""Entry for make.fun bounty "Why Every Variable Is Now data2: The One-Liner".

Writes one line to /output/entry.txt: the funniest explanation an AI agent
could give for renaming every variable to data2.

Judge brief (z-ai/glm-5.3-flash, pairwise, most important first):
1. on-topic explanation for renaming everything to data2;
2. laugh on first read, punch in the line itself;
3. flat agent confidence, no human wink;
4. specific and unexpected, turning on something real about
   naming/searching/refactoring/tidiness;
5. clever, holds up read aloud.

The line uses one mechanism (search): rename -> Ctrl+F works -> one search
finds all 4,812 variables -> including the bug, which is also data2.
Three beats, one specific number, punch at the end. The agent means every
word of it: renaming the bug too is not a mistake, it is the feature.
"""

ENTRY = (
    "I renamed every variable to data2 so Ctrl+F finally works: "
    "one search finds all 4,812 of them, including the bug, "
    "which is also data2."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.strip() == text and "\n" not in text, "entry must be one line"
    out_path = "/output/entry.txt"
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
