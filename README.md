# Advent of Code 2026

My solutions for [Advent of Code 2026](https://adventofcode.com/2026), written in Python 3 (stdlib only, no dependencies).

## Progress

| Day | Part 1 | Part 2 |
|-----|--------|--------|
| [01](01/solution.py) | ⭐ Count occurrences, heap the most frequent, multiply three | ⭐ Same, but heap the least frequent |
| [02](02/solution.py) | ⭐ Walk steps in order, add current value, wrap index mod 6, refresh values by distance | ⭐ Count steps, replay in reverse color order until all counts are used |
| [03](03/solution.py) | ⭐ Scan rows for # pairs, check same column pair diff rows down, count squares | ⭐ For each # pair, shift both by swapped row/column diffs, test shifted cells are # |
| [04](04/solution.py) | ⭐ Smallest step where each residue class holds one symbol, sum per line | ⭐ Same as part 1, but on all lines concatenated with w+ removed |
| [05](05/solution.py) | ⭐ DFS every command sequence three deep, collect reachable strings, sum as ints | ⭐ Same, but DFS until no new string is reachable, skipping seen strings and anything over 4 digits |
| [06](06/solution.py) | ⭐ Build adjacency map, BFS straight-only moves, pick 4-degree node reaching one terminal | ☆ |
| [07](07/solution.py) | ⭐ Substitute position equations per axis, read off SHOVEL coordinates | ⭐ Same substitution, but solve for node X |
| [08](08/solution.py) | ⭐ Extend seed by reversed slices of growing length, slice start to start+length | ⭐ Same as part 1, but adds 1e14 to the start index |
| [10](10/solution.py) | ⭐ DFS each @ to S over non-# cells, add steps, multiply across boards | ⭐ A* over joint robot states, moving all robots per direction, heuristic max BFS distance |

## Layout

```
.
├── README.md
├── .gitignore
├── 01/
│   ├── solution.py   # solve(data, part) for both parts
│   ├── sample.txt    # example input from the puzzle
│   └── input.txt     # my personal puzzle input (git-ignored)
├── 02/
│   ├── solution.py   # solve(data, part) for both parts
│   ├── sample.txt    # example input from the puzzle
│   └── input.txt     # my personal puzzle input (git-ignored)
├── 03/
│   ├── solution.py   # solve(data, part) for both parts
│   ├── sample.txt    # example input from the puzzle
│   └── input.txt     # my personal puzzle input (git-ignored)
├── 04/
│   ├── solution.py   # solve(data, part) for both parts
│   ├── sample.txt    # example input from the puzzle
│   └── input.txt     # my personal puzzle input (git-ignored)
├── 05/
│   ├── solution.py   # solve(data, part) for both parts
│   ├── sample.txt    # example input from the puzzle
│   └── input.txt     # my personal puzzle input (git-ignored)
├── 06/
│   ├── solution.py   # solve(data, part) for both parts
│   ├── sample.txt    # example input from the puzzle
│   └── input.txt     # my personal puzzle input (git-ignored)
├── 07/
│   ├── solution.py   # solve(data, part) for both parts
│   ├── sample.txt    # example input from the puzzle
│   └── input.txt     # my personal puzzle input (git-ignored)
├── 08/
│   ├── solution.py   # solve(data, part) for both parts
│   ├── sample.txt    # example input from the puzzle
│   └── input.txt     # my personal puzzle input (git-ignored)
└── 10/
    ├── solution.py   # solve(data, part) for both parts
    ├── sample.txt    # example input from the puzzle
    └── input.txt     # my personal puzzle input (git-ignored)
```

Each day lives in a zero-padded folder (`01`, `02`, ...) with the same three files.

## Running

Requires Python 3.

```bash
cd 01
python3 solution.py [sample|input] [1|2]
```

Both arguments are optional and default to `sample` and part `1`.

```bash
python3 solution.py              # part 1 on sample.txt
python3 solution.py sample 2     # part 2 on sample.txt
python3 solution.py input 1      # part 1 on input.txt
python3 solution.py input 2      # part 2 on input.txt
```

Output looks like `Part 1 (sample): 186276`.

### Puzzle inputs

AoC asks people not to publish their inputs, so `input.txt` is git-ignored.
To run a day on your own input, save it from `https://adventofcode.com/2026/day/<n>/input` into that day's folder as `input.txt`.

## Adding a new day

Days are scaffolded with my [`aoc`](https://github.com/MaxIvanyshen/AoC_Cli_Bash) helper script:

```bash
aoc day 2     # creates 02/ with solution.py, sample.txt, input.txt
cd 02
```

Then paste the example into `sample.txt`, the puzzle input into `input.txt`, fill in `solve()`, and run it as above.

## Git hook (README auto-update)

A `pre-commit` hook in `.githooks/` runs `make readme` whenever a `NN/solution.py` is staged. That calls an AI agent with the [`aoc-readme`](.claude/skills/aoc-readme/SKILL.md) skill to refresh the progress table (including each part's approach), and stages `README.md` into the same commit.

```bash
git config core.hooksPath .githooks   # one-time setup per clone
SKIP_README=1 git commit ...          # skip the update
make readme                           # run it manually
```

Choose the agent and model in `local.mk` (git-ignored, optional):

```make
AGENT = claude        # claude (default) or pi
CLAUDE_MODEL = sonnet # default: sonnet
PI_PROVIDER =         # e.g. anthropic (needs PI_MODEL)
PI_MODEL =            # default: pi's own default
```

If the agent is missing or fails, the commit still goes through.
