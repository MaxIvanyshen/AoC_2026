#!/usr/bin/env python3
import sys
import heapq

def parse_input(filename):
    with open(filename) as f:
        return f.read().strip()

def solve(data, part=1):
    nums = [int(n) for n in data.split("\n")]
    d = dict()
    for n in nums:
        d[n] = d.get(n, 0) + 1
    h = []
    for n in nums: 
        if not n in d:
            continue
        heapq.heappush(h, ((-1)**part * d[n], n))
        del d[n]
    return heapq.heappop(h)[1] * heapq.heappop(h)[1] * heapq.heappop(h)[1]

if __name__ == "__main__":
    input_type = sys.argv[1] if len(sys.argv) > 1 else "sample"
    part = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    
    filename = f"{input_type}.txt"
    data = parse_input(filename)
    result = solve(data, part)
    
    print(f"Part {part} ({input_type}): {result}")

