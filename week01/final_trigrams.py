import random

with open("names.txt") as file:
    names = file.read().splitlines()

trigram_counts = {}

for name in names:
    padded = ".." + name + "."
    for letter1, letter2, letter3 in zip(padded, padded[1:], padded[2:]):
        trigram_counts[(letter1, letter2, letter3)] = trigram_counts.get((letter1, letter2, letter3), 0) + 1
total = 0
for name in names:
    total += len(name) + 1

assert sum(trigram_counts.values()) == total

def sample_next(letter1, letter2):
    matched = {}
    for (l1, l2, l3), count in trigram_counts.items():
        if letter1 == l1 and letter2 == l2:
            matched[l3] = count

    return random.choices(list(matched.keys()), weights=list(matched.values()))[0]

def generation():
    window = [".", "."]
    name = ""
    while True:
        next_letter = sample_next(window[0], window[1])
        if next_letter == ".":
            break
        name += next_letter
        window = (window[1], next_letter)
    return name


for _ in range(10):
    print(generation())