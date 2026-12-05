#!/usr/bin/env python3
import sys
import re

sys.setrecursionlimit(20000) # raise the max recursion depth

def parse_input(filename):
    with open(filename) as f:
        return f.read().strip()

def append(curr, match):
    return (curr + match.group(0)) if curr != "0" else match.group(0)

def backspace(curr, match):
    new = curr[:len(curr)-1]
    return new if new != "" else "0"

def octal(curr, match):
    return str(oct(int(curr)))[2:]

def mul(curr, match):
    return str(int(curr) * int(match.group(0)[1:]))

def div(curr, match):
    return str(int(curr) // int(match.group(0)[1:]))

def replace(curr, match):
    x, y = match.groups()
    return curr.replace(x, y)

handlers = {
    r"(\d+)->(\d+)": replace,
    r"\*\d+": mul,
    r"\/\d+": div,
    r"\d+": append,
    "bksp": backspace,
    "oct": octal,
}

def apply_command(curr, command):
    for (regex, handler) in handlers.items():
        match = re.fullmatch(regex, command)
        if match:
            new = handler(curr, match)
            return new, len(new) > 4
    return curr, False

seenp1 = set()
seenp2 = set()

def dfs(curr, commands, step, part=1):
    if part == 1 and step == 3:
        return
    for command in commands:
        new_curr, overflow = apply_command(curr, command)
        if part == 1:
            if (new_curr, step+1) in seenp1:
                continue
            seenp1.add((new_curr, step+1))
        else:
            if overflow or new_curr in seenp2:
                continue
            seenp2.add(new_curr)
        dfs(new_curr, commands, step + 1, part)

def solve(data, part=1):
    commands = list(command[1:len(command)-1] for command in data.split(" "))
    dfs("0", commands, 0, part)
    values = {v for v, _ in seenp1} if part == 1 else seenp2
    return sum(int(v) for v in values)

if __name__ == "__main__":
    input_type = sys.argv[1] if len(sys.argv) > 1 else "sample"
    part = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    
    filename = f"{input_type}.txt"
    data = parse_input(filename)
    result = solve(data, part)
    
    print(f"Part {part} ({input_type}): {result}")

