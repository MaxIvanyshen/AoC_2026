#!/usr/bin/env python3
import sys
from collections import deque

def parse_input(filename):
    with open(filename) as f:
        return f.read().strip()


def hops_to_end(point, adj):
    adj = {k: set(v) for k, v in adj.items()}   # O(1) membership
    seen = set()
    q = deque([(point, None, 0)])
    ans = set()
    while q:
        curr, prev, hops = q.popleft()
        if curr in seen:
            continue
        seen.add(curr)
        if len(adj[curr]) < 4:
            ans.add(hops)
            continue
        for n in adj[curr]:
            if n == prev:
                continue
            if prev is not None and any(
                nn != curr and nn in adj[prev] for nn in adj[n]
            ):
                continue            # n is a turn, not straight
            q.append((n, curr, hops + 1))
    return ans

def solve(data, part=1):
    lines = data.split("\n")
    adj = dict()
    for line in lines:
        from_to = line.split("-")
        fromInt = int(from_to[0])
        to = [int(n) for n in from_to[1].split(",")]   
        adj[fromInt] = adj.get(fromInt, []) + to
        for t in to:
            adj[t] = adj.get(t, []) + [fromInt]
    if part == 1:
        for point, neighbors in adj.items():
            if len(neighbors) == 4:
                s = hops_to_end(point, adj)
                if len(s) == 1:
                    return point
    else:
        pass

if __name__ == "__main__":
    input_type = sys.argv[1] if len(sys.argv) > 1 else "sample"
    part = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    
    filename = f"{input_type}.txt"
    data = parse_input(filename)
    result = solve(data, part)
    
    print(f"Part {part} ({input_type}): {result}")

