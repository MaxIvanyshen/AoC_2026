#!/usr/bin/env python3
import sys

def parse_input(filename):
    with open(filename) as f:
        return f.read().strip()

DIRS = [
        (1,0),
        (0,1),
        (-1,0),
        (0,-1)
]   

def backtrack(board, curr, parent, step=0):
    i, j = curr
    if board[i][j] == "S":
        return step
    children = []
    for (rd,cd) in DIRS:
        if i + rd < 0 and j + cd < 0 and i + rd >= len(board) and j + cd >= len(board[i]):
            continue
        if board[i+rd][j+cd] == "#":
            continue
        if (i+rd,j+cd) == parent:
            continue
        children.append(backtrack(board, (i+rd,j+cd), curr, step+1))

    return min(children) if children else float('inf')

def backtrack_g2(board, curr, parents, step):
    # curr is now an array [(i,j),(i1,j1)...]. parents is too
    return 0


def count_board(board):
    starts = []
    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j] == "@":
                starts.append((i,j))

    ans = 0
    if part == 1:
        for s in starts:
            ans += backtrack(board, s, None)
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


    if part == 1:
        ans = 1
        for board in boards:
            ans *= count_board(board)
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

