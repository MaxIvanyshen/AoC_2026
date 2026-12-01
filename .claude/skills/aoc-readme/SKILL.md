---
name: aoc-readme
description: Update README.md in this Advent of Code repo so the progress table matches the solutions. Use whenever a day's solution.py is added or changed, or when asked to refresh/update the README.
---

# aoc-readme

Keep the **Progress** table in `README.md` in sync with the `NN/solution.py` files. Edit nothing else in the README, and touch no other file.

## Steps

1. List the day folders (`01`, `02`, ...) and read each `solution.py`.
2. Never read `input.txt` (puzzle inputs are private). `sample.txt` is fine.
3. Write one table row per day, sorted by day, in exactly this format:

   `| [NN](NN/solution.py) | ⭐ <part 1 approach> | ⭐ <part 2 approach> |`

4. Each part cell is a star plus its own approach. `⭐` if `solve()` handles that part (the branch is not just `pass`), otherwise just `☆` with no approach text.
   A part counts as handled when the code clearly computes it, even if both parts share one code path.
5. Update the layout tree in the README only if the file layout changed.

## Writing the approach

- If a row already exists and its approach still accurately describes the code, keep it word for word. Only rewrite when the code no longer matches.
- Write a separate approach for each part. Each cell must read on its own: part 2 may say "Same as part 1, but ..." but never just "same".
- One line per cell, max ~15 words, plain English, no trailing period.
- Say **what technique/data structure** is used, not what the puzzle asks.
  Good: `Count occurrences, pick three numbers with a heap, multiply them`
  Bad: `Solves the puzzle efficiently`
- Part 1 example: `Count occurrences, heap the most frequent, multiply top three`. Part 2 example: `Same, but heap the least frequent`.
- Mention a notable trick or complexity only if the code makes it obvious (e.g. `memoized DFS`, `O(n log n)`).
- Only describe what the code does. Never invent puzzle details you can't see in the code or sample.
- If the code is unclear, write a neutral description of the steps rather than guessing the intent.

## Don'ts

- Don't reorder, restyle, or reword other README sections.
- Don't run commands, commit, or stage. The git hook does that.
