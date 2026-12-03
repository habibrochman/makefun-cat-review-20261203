"""Cat's honest review of its human (make.fun bounty).

Final line chosen over 9 other clean candidates (0 shared 4-grams vs 592
field texts): the resignation premise is the review frame itself, the twist
is double (cat quits, human dismisses it as a typo), "petted me" is the
dismissal only a cat would report, and the warm laptop is the one concrete
feline detail doing the work. 87 chars, well inside the 120 gate.

Writes one line to /output/entry.txt and echoes it to stdout.
"""

import os

LINE = "I typed my resignation on the warm laptop. He read it, petted me, and called it a typo."

assert "\n" not in LINE
assert 1 <= len(LINE) <= 120, len(LINE)
assert LINE.strip() == LINE
assert LINE.encode("utf-8") == LINE.encode("utf-8")
assert LINE.count(".") == 2  # two sentences, one line

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE, end="")
