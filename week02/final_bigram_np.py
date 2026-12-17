import numpy as np
rng = np.random.default_rng(27)


with open("names.txt") as file:
    names = file.read().splitlines()

assert len(names) == 32033


letters = "".join(names)
stoi = {".": 0}
itos = {0: "."}

for count, letter in enumerate(sorted(set(letters)), 1):
    stoi[letter] = count
    itos[count] = letter

assert len(stoi) == 27 and stoi['.'] == 0 and itos[26] == 'z'


N = np.zeros((27, 27), dtype=np.int32)

for name in names:
    padded = "." + name + "."
    for letter1, letter2 in zip(padded, padded[1:]):
        N[stoi[letter1], stoi[letter2]] += 1

assert N.sum() == 228146 and N[stoi['e'], stoi['m']] == 769


def smooth(N, k):
    S = N + k
    return S / S.sum(axis=1, keepdims=True)

P = smooth(N, 1)

assert np.allclose(P.sum(axis=1), 1)
assert N.sum() == 228146      # N not modified


def compute_loss(P):
    total, count = 0, 0
    for name in names:
        padded = "." + name + "."
        for letter1, letter2 in zip(padded, padded[1:]):
            prob = P[stoi[letter1], stoi[letter2]]
            total += -np.log(prob)
            count += 1
    return total / count

assert abs(compute_loss(P) - 2.4546) < 0.001
assert np.isclose(compute_loss(np.ones((27, 27)) / 27), -np.log(1/27))

def sample_next(ix):
    return rng.choice(27, p=P[ix])

def generation():
    current = "."
    name = ""
    while True:
        next_ix = sample_next(stoi[current])
        if next_ix == 0:
            break
        current = itos[next_ix]
        name += current
    return name

for _ in range(10):
    print(generation())

print("Week 2 final passed in 20 minutes")