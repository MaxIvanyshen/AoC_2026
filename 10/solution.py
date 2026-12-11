#!/usr/bin/env python3
import sys
import copy
from collections import deque

#sys.setrecursionlimit(40000)

def parse_input(filename):
    with open(filename) as f:
        return f.read().strip()

DIRS = [
        (0,1),
        (1,0),
        (-1,0),
        (0,-1)
]   

def bfs(board, start):
    q = deque([(start, 0)])
    seen = set()
    while q:
        curr, step = q.pop()
        if curr in seen:
            continue
        seen.add(curr)
        i, j = curr
        if board[i][j] == "S":
            return step
        for (rd, cd) in DIRS: 
            if i+rd < 0 or j+cd < 0 or i+rd >= len(board) or j+cd >= len(board[0]):
                continue
            if board[i+rd][j+cd] == "#":
                continue
            q.appendleft(((i+rd,j+cd), step+1))

    return -1

def count_board(board, part=1):
    starts = []
    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j] == "@":
                starts.append((i,j))

    ans = 0
    if part == 1:
        for s in starts:
            #ans += backtrack(board, s, None)
            ans += bfs(board, s)
        return ans


def solve(data, part=1):
    boards = []
    board = []
    for line in data.splitlines():
        if line.strip() == "":
            boards.append(board.copy())
            board = []
            continue
        board.append(line)
    boards.append(board.copy())


    ans = 1
    for board in boards:
        ans *= count_board(board, part)
    return ans
    #return count_board(boards[0], part)

if __name__ == "__main__":
    input_type = sys.argv[1] if len(sys.argv) > 1 else "sample"
    part = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    
    filename = f"{input_type}.txt"
    data = parse_input(filename)
    result = solve(data, part)
    
    print(f"Part {part} ({input_type}): {result}")

