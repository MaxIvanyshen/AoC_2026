#!/usr/bin/env python3
import sys
from collections import deque

def parse_input(filename):
    with open(filename) as f:
        return f.read().strip()

def solve(data, part=1):
    lines = [s for s in data.split("\n")]
    board = []
    for l in lines:
        board.append([c for c in l])

    ans = 0
    r = c = len(board)

    if part == 1:
        for i in range(r):
            for j in range(c):
                if board[i][j] == "#":
                    for k in range(j+1, len(board[i])):
                        if board[i][k] == "#":
                            diff = k - j
                            if i + diff < len(board) and board[i+diff][j] == "#" and board[i+diff][k] == "#":
                                ans += 1
        return ans
    else:
        pass

if __name__ == "__main__":
    input_type = sys.argv[1] if len(sys.argv) > 1 else "sample"
    part = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    
    filename = f"{input_type}.txt"
    data = parse_input(filename)
    result = solve(data, part)
    
    print(f"Part {part} ({input_type}): {result}")

