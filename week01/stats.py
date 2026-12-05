with open("names.txt") as file:
    names = file.read().splitlines()
print(len(names))
print(names[:5])
shortest = min(names, key=len)
longest = max(names, key=len)
print("shortest:", shortest, len(shortest))
print("longest:", longest, len(longest))

counts = {}
for name in names:
    counts[name[0]] = counts.get(name[0], 0) + 1
print(counts["a"])
print(sum(counts.values()))

sorted_pairs = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)

for letter, count in sorted_pairs[:10]:
    print(letter, count)

