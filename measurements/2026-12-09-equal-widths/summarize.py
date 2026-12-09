"""Median table from run_benchmark_arms per-rep logs; a case counts only if every arm finished.
Ratios are median time over main024's: below 1 is faster than main.

    python summarize.py cold-part1.log cold-part2.log > cold.md
"""

import ast
import re
import statistics
import sys
from collections import defaultdict

LINE = re.compile(r"^(.{14}) (\S+)\s+(\S+)\s+rep (\d+)\s+(\{.*\})$")
BASE = "main024"

reps = defaultdict(lambda: defaultdict(list))
paths = defaultdict(lambda: defaultdict(set))
for path in sys.argv[1:]:
    seen = set()  # a case is taken from the last log that ran it, not mixed across logs
    for line in open(path):
        m = LINE.match(line.rstrip("\n"))
        if not m:
            continue
        label, image, arm, _, d = m.groups()
        d = ast.literal_eval(d)
        key = (label.strip(), image.split("/")[-1])
        if key not in seen:
            seen.add(key)
            reps.pop(key, None)
            paths.pop(key, None)
        reps[key][arm].append(d["decoded"])
        paths[key][arm].add(d["pools"])

ARMS = list(dict.fromkeys(a for by_arm in reps.values() for a in by_arm))
ARMS.sort(key=lambda a: (a != BASE, a))  # base first
OTHERS = [a for a in ARMS if a != BASE]
print("| case | image | n | " + " | ".join(f"{a} (s)" for a in ARMS)
      + "".join(f" | {a} / {BASE}" for a in OTHERS) + " |")
print("|---|---|---:|" + "---:|" * (len(ARMS) + len(OTHERS)))
for key, by_arm in reps.items():
    if set(by_arm) != set(ARMS):
        continue
    n = min(len(by_arm[a]) for a in ARMS)
    if n < 5 or len({len(by_arm[a]) for a in ARMS}) > 1:
        continue  # an arm short of reps: the run was cut inside this case
    med = {a: statistics.median(by_arm[a]) for a in ARMS}
    # time ratio: < 1 means the arm is faster than main024
    print(f"| {key[0]} | {key[1]} | {n} | " + " | ".join(f"{med[a]:.3f}" for a in ARMS)
          + "".join(f" | {med[a] / med[BASE]:.2f}" for a in OTHERS) + " |")

print("\nPaths seen (pools line, distinct values per arm):\n")
for key, by_arm in paths.items():
    for a in ARMS:
        if by_arm[a]:
            vals = sorted({re.sub(r"\(\d+, \d+\)\)$", "(...)", v) if "jobs" in v else v
                           for v in by_arm[a]})
            print(f"- {key[0]} / {key[1]} / {a}: {'; '.join(vals[:2])}{' ...' if len(vals) > 2 else ''}")
