import random

with open("names.txt") as file:
    names = file.read().splitlines()

bigram_counts = {}

for name in names:
    padded = "." + name + "."
    for letter1, letter2 in zip(padded, padded[1:]):
        bigram_counts[(letter1, letter2)] = bigram_counts.get((letter1, letter2), 0) + 1
total = 0
for name in names:
    total += len(name) + 1
assert sum(bigram_counts.values()) == total


sort = sorted(bigram_counts.items(), key=lambda item: item[1], reverse=True)

for (l1, l2), v in sort[:10]:
    print(l1, l2, v)


def sample_next(letter):
    matched = {}
    for (l1, l2), v in bigram_counts.items():
        if l1 == letter:
            matched[l2] = v
    best = random.choices(list(matched.keys()), weights=list(matched.values()))
    return best[0]

def generation():
    current = "."
    name = ""
    while True:
        next_letter = sample_next(current)
        if next_letter == ".":
            break
        current = next_letter
        name += next_letter
    return name


for _ in range(10):
    print(generation())