import random

with open("names.txt") as file:
    names = file.read().splitlines()

bigram_counts = {}

for name in names:
    padded = "." + name + "."
    for letter1, letter2 in zip(padded, padded[1:]):
        bigram_counts[(letter1, letter2)] = bigram_counts.get((letter1, letter2), 0) + 1

print(bigram_counts[("e", "m")])
print(len(bigram_counts))
print(sum(bigram_counts.values()))
expected_total = 0
for name in names:
    expected_total += len(name) + 1
print(expected_total)

pairs = sorted(bigram_counts.items(), key=lambda item: item[1], reverse=True)

for (letter1, letter2), number in pairs[:15]:
        print(letter1, letter2, number)


def most_likely_next(letter):
    matched = {}
    for (letter1, letter2), count in bigram_counts.items():
        if letter1 == letter:
            matched[letter2] = count
    best = max(matched.items(), key=lambda item: item[1])
    return best[0]

print(most_likely_next("."))
print(most_likely_next("a"))
print(most_likely_next("q"))

def generation():
    current = "."
    name = ""
    while True:
        next_letter = most_likely_next(current)
        if next_letter == ".":
            break
        name += next_letter
        current = next_letter
    return name

print(generation())


def sample_next(letter):
    matched = {}
    for (letter1, letter2), count in bigram_counts.items():
        if letter1 == letter:
            matched[letter2] = count

    best = random.choices(list(matched.keys()), weights=list(matched.values()))
    return best[0]

def generate_sampled():
    current = "."
    name = ""
    while True:
        next_letter = sample_next(current)
        if next_letter == ".":
            break
        name += next_letter
        current = next_letter
    return name


for _ in range(10):
    print(generate_sampled())

