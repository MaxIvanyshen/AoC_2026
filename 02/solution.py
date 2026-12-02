#!/usr/bin/env python3
import sys

s = "roygbv"
N = 6

def parse_input(filename):
    with open(filename) as f:
        return f.read().strip()

def jump(step, ans, idx, d):
    ans += d[step]
    idx = (idx + d[step]) % N
    c = 0
    for i in range(idx, -1, -1): 
        d[s[i]] = N - c
        c += 1
    c = 1
    for i in range(idx + 1, len(s)): 
        d[s[i]] = c
        c += 1

    return ans, idx, d

def solve(data, part=1):
    d = dict()
    for (i, c) in enumerate(s):
        d[c] = i
    d['r'] = N # start
    ans = 0 
    idx = 0
    if part == 1:
        for step in data:
            ans, idx, d = jump(step, ans, idx, d)
        return ans
    else:
        data_d = dict()
        for step in data: 
            data_d[step] = data_d.get(step, 0) + 1
        sidx = 0 
        while len(data_d) > 0:
            step = s[sidx]
            if step in data_d:
                ans, idx, d = jump(step, ans, idx, d)
                data_d[step] = data_d.get(step, 0) - 1
                if data_d[step] <= 0:
                    sidx -= 1
                    del data_d[step]
            else:
                sidx -= 1
            if sidx < 0:
                sidx = N + sidx
        return ans

if __name__ == "__main__":
    input_type = sys.argv[1] if len(sys.argv) > 1 else "sample"
    part = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    
    filename = f"{input_type}.txt"
    data = parse_input(filename)
    result = solve(data, part)
    
    print(f"Part {part} ({input_type}): {result}")

