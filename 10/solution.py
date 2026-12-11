#!/usr/bin/env python3
import sys
from collections import deque
import heapq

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

def part2(board, robots):
    dist = dict()   
    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j] != "#":
                dist[(i,j)] = bfs(board, (i,j))

    h = max([dist[robot] for robot in robots])
    q = [(h, 0, tuple(robots))] # heap - priority queue
    seen = set()    
    while q:
        _, g, currents = heapq.heappop(q)
        if tuple(currents) in seen:
            continue
        seen.add(tuple(currents))
        end = True
        for (i,j) in currents:
            if board[i][j] != "S":
                end = False
                break
        if end:
            return g
        for (rd, cd) in DIRS:
            new_currents = list(currents).copy()
            for (idx,(i,j)) in enumerate(currents): 
                if i+rd < 0 or j+cd < 0 or i+rd >= len(board) or j+cd >= len(board[0]):
                    continue
                if board[i+rd][j+cd] == "#":
                    continue
                new_currents[idx] = (i+rd,j+cd)
            h = max([dist[robot] for robot in new_currents])
            heapq.heappush(q, (g+1+h, g+1, tuple(new_currents)))
    return -1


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

    if part == 1:
        ans = 0
        for s in starts:
            ans += bfs(board, s)
        return ans
    return part2(board, starts)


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

if __name__ == "__main__":
    input_type = sys.argv[1] if len(sys.argv) > 1 else "sample"
    part = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    
    filename = f"{input_type}.txt"
    data = parse_input(filename)
    result = solve(data, part)
    
    print(f"Part {part} ({input_type}): {result}")

