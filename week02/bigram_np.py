import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(42)

with open("names.txt") as file:
    names = file.read().splitlines()

setted = set("".join(names))


stoi = {".": 0}
itos = {0: "."}

for count, letter in enumerate(sorted(setted), 1):
    stoi[letter] = count
    itos[count] = letter


N = np.zeros((27, 27), dtype=np.int32)

for name in names:
    padded = "." + name + "."
    for letter1, letter2 in zip(padded, padded[1:]):
        row = stoi[letter1]
        col = stoi[letter2]
        N[row, col] += 1


assert len(stoi) == 27
assert stoi['.'] == 0 and stoi['a'] == 1 and stoi['z'] == 26
assert all(itos[stoi[ch]] == ch for ch in stoi)
print("Step 1 passed")

assert N.shape == (27, 27)
assert N[stoi['e'], stoi['m']] == 769
assert N.sum() == 228146
assert N[0, 0] == 0
print("Step 2 passed")


plt.figure(figsize=(12, 12))
plt.imshow(N, cmap="Blues")
plt.xticks(range(27), [itos[x] for x in range(27)])
plt.yticks(range(27), [itos[x] for x in range(27)])
plt.tick_params(axis="x", top=True, labeltop=True, bottom=False, labelbottom=False)
plt.savefig("bigram_counts.png")
plt.show()



P = N / N.sum(axis=1, keepdims=True)

assert P.shape == (27, 27)
assert np.allclose(P.sum(axis=1), 1), "every row must sum to 1"
assert abs(P[stoi['.'], stoi['a']] - 4410 / 32033) < 1e-9
print("Step 4 passed")


plt.figure(figsize=(12, 12))
plt.imshow(P, cmap="Blues")
plt.xticks(range(27), [itos[x] for x in range(27)])
plt.yticks(range(27), [itos[x] for x in range(27)])
plt.tick_params(axis="x", top=True, labeltop=True, bottom=False, labelbottom=False)
plt.show()


def sample_next(ix):
    row = P[ix]
    return rng.choice(27, p=row)

def generate_sampled():
    current = "."
    name = ""
    while True:
        next_ix = sample_next(stoi[current])
        if next_ix == 0:
            break
        current = itos[next_ix]
        name += itos[next_ix]
    return name

for _ in range(20):
    print(generate_sampled())



name = ".emma."
av = 0
count = 0
for letter1, letter2 in zip(name, name[1:]):
    row = stoi[letter1]
    col = stoi[letter2]
    prob = P[row, col]
    loss = -np.log(prob)
    av += loss
    count += 1
    print("pair:", (letter1, letter2), "prob:", prob, "loss:", loss)

print(av/count)

def compute_loss(P):
    total, count = 0, 0
    for name in names:
        padded = "." + name + "."
        for letter1, letter2 in zip(padded, padded[1:]):
            prob = P[stoi[letter1], stoi[letter2]]
            total += -np.log(prob)
            count += 1
    return total/count





bigram_loss = compute_loss(P)
uniform_loss = compute_loss(np.ones((27, 27)) / 27)

print(bigram_loss)
print(uniform_loss)