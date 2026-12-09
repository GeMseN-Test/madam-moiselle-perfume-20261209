"""Madam Moiselle perfume recipe entry.

Writes one short DIY recipe to /output/entry.txt.
The recipe is 275 characters, inside the 1-280 gate, and lists
all fourteen public notes with parts summing to 100, plus
dilution, maceration and safety notes.
"""

import os

RECIPE = (
    "Top22: bergamot FCF7 orange6 mandarin5 orange blossom4. "
    "Heart28: Turkish rose12 jasmine8 ylang5 mimosa3. "
    "Base50: patchouli18 white musk14 vanilla6 tonka5 vetiver4 opoponax3. "
    "Mix base\u2192heart\u2192top, make 18% in perfumer alcohol, "
    "macerate 21d dark, filter. Patch-test; IFRA limits."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 280, "recipe must fit the 1-280 character gate"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
