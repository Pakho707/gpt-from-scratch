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