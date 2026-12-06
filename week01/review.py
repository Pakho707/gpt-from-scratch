with open("names.txt") as file:
    names = file.read().splitlines()

last_letter = {}

for name in names:
    last = name[-1]
    last_letter[last] = last_letter.get(last, 0) + 1

letters_sorted = sorted(last_letter.items(), key=lambda item: item[1], reverse=True)

for letter, number in letters_sorted[:5]:
    print(letter, number)


name_length = {}

for name in names:
    name_length[len(name)] = name_length.get(len(name), 0) + 1

names_sorted = sorted(name_length.items())

for length, number in names_sorted:
    print(length, number)



print(len(names))
count = 0
for length, number in names_sorted:
    count += number
print(count)

maximum = max(name_length)

for name in names:
    if len(name) == maximum:
        print(name)

trigrams = {}
for name in names:
    padded = "." + name + "."
    for letter1, letter2, letter3 in zip(padded, padded[1:], padded[2:]):
        trigrams[(letter1, letter2, letter3)] = trigrams.get((letter1, letter2, letter3), 0) + 1

trigrams_sorted = sorted(trigrams.items(), key=lambda item: item[1], reverse=True)

for (letter1, letter2, letter3), count in trigrams_sorted[:5]:
    print(letter1, letter2, letter3, count)


total = 0

for letters, count in trigrams_sorted:
    total += count
print(total)

trigrams_total = sum(len(name) for name in names)
print(trigrams_total)



def names_with(letter):
    count = 0
    for name in names:
        if letter in name:
            count += 1
    return count

print(names_with("a"))
print(names_with("z"))
print(names_with("q"))