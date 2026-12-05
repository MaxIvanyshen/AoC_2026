#!/usr/bin/env python3
import sys

def parse_input(filename):
    with open(filename) as f:
        return f.read().strip()

def solve_line(line):
    for i in range(1, len(line)+1):
        groups = tuple(set(line[n::i].replace("?", "")) for n in range(i))
        if all(len(group) <= 1 for group in groups):
            return i
    return 0

def solve(data, part=1):
    if part == 1:
        lines = data.split("\n")
        ans = 0
        for line in lines:
            ans += solve_line(line)
        return ans
    else: 
        return solve_line(data.replace("\n", "").replace("w+", ""))

if __name__ == "__main__":
    input_type = sys.argv[1] if len(sys.argv) > 1 else "sample"
    part = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    
    filename = f"{input_type}.txt"
    data = parse_input(filename)
    result = solve(data, part)
    
    print(f"Part {part} ({input_type}): {result}")

