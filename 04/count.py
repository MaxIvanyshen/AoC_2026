
def parse_input(filename):
    with open(filename) as f:
        return f.read().strip()

data = parse_input("input.txt")
ans = 0
count = 0
for l in data.split("\n"):
    count += 1
    pot = "?"*len(l)
    if l == pot and len(l) > ans:
        ans = len(l)
print(count, ans)
