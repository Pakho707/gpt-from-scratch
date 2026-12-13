# GPT From Scratch – Notes

## Week 1 – Days 1-2: stats.py

### Obstacles
1. FileNotFoundError on names.txt
   - What happened: I wasn't running the file from the right folder. open("names.txt") looks in the folder I run the command from, not next to the script.
   - Time lost: 10 minutes
   - What fixed it: I checked the path with `pwd` and ran the script from week01/.
2. KeyError when counting first letters
   - What happened: I wrote `if counts[name[0]] not in counts`. That reads the value for the letter, which doesn't exist yet, so it crashes. I had to check the key: `if name[0] not in counts`.
   - Time lost: 10 minutes
   - What fixed it: checking the key instead of the value.
3. SyntaxError: "cannot assign to function call" with .get()
   - What happened: .get() returns a value, and you can't store a value into a value. The spot to store into is counts[letter].
   - Time lost: 10 minutes
   - What fixed it: I put counts[letter] on the left of the = and .get() on the right.

### Explanation: what key= does
key= is a function that Python applies to each item before comparing.
Without key=, min(names) compares names alphabetically, so it returns "aaban", the first one in the alphabet.
With key=len and a tie on length, min returns the first one in list order.

### What clicked
I'm faster at writing Python and I know the syntax better.

### Clip
clips/week01_stats_output.mov

---

## Week 1 – Day 3: bigrams.py

### Obstacles
1. Wrong counts: typo in the .get() key
   - What happened: I wrote `.get((letter1, letter1), 0)` instead of `(letter1, letter2)`, so each pair was counted on top of another pair's count. Pairs like "nq" showed 1,862.
   - Time lost: 5-10 minutes
   - What fixed it: reading the numbers and noticing they made no sense, then comparing the key on each side of the =.
2. Missing start/end markers
   - What happened: I zipped the raw name instead of ".name.", so no pair contained "." (575 pairs instead of 627).
   - Time lost: 5-10 minutes
   - What fixed it: building `padded = "." + name + "."` before zipping.
3. Nested unpacking
   - What happened: I tried `for l1, l2 in pair`, which loops over the pair one character at a time and crashes with ValueError.
   - Time lost: 5-10 minutes
   - What fixed it: unpacking in the for line itself: `for (letter1, letter2), number in ...`

### What the top pairs tell me
The pairs ending with "." show the most common last letters of names: n, a and e.
7 of the top 15 pairs contain "a", so a model trained on these counts will predict "a" most often.

### Habit learned
Check a result two independent ways: `sum(bigram_counts.values())` and `sum(len(name) + 1 for name in names)` both give 228,146.

---

## Week 1 – Days 1-3 review (review.py, 43 min)

### Bug that worked by luck
`maximum = list(name_length.keys())[-1]` gave the right answer only by chance.
Why it was fragile: a dict keeps keys in the order they were first added, not sorted. 15 happened to be added last because long names are rare and come late in the list.
Why `max(name_length)` is safe: max on a dict compares its keys, so it always returns the biggest length, whatever the order.

### Formulas
- Bigrams per name: n + 1
- Trigrams per name: n (a window of 3 fits n + 2 - 2 times in ".name."), so the total number of trigrams equals the total number of letters.

---

## Week 1 – Day 4: first predictions (bigrams.py)

### What I built
- `most_likely_next(letter)`: returns the character that most often follows a letter.
- `generation()`: builds a name by always taking the most likely next letter (greedy).
- `sample_next(letter)` + `generate_sampled()`: picks the next letter at random, weighted by the bigram counts.

### Obstacles
1. The while loop never ran
   - What happened: the loop checked "is the last letter a dot?" before adding anything, and the name started with a dot, so the condition was false from the start and it returned ".".
   - Time lost: 5-10 minutes
   - What fixed it: `while True:` and `break` when the next letter is ".", so the check happens after picking a letter.
2. random.choices arguments
   - What happened: I passed the pairs (`.items()`) instead of the letters, put the weights list inside another list, and once passed the counts as the options.
   - Time lost: 5-10 minutes
   - What fixed it: options = `list(matched.keys())` (the letters), weights = `list(matched.values())` (the counts), in the same order.
3. Sending code without running it
   - What happened: I sent 3 versions of `sample_next` that I hadn't run. Each error would have shown up in 2 seconds.
   - Time lost: 5-10 minutes
   - What fixed it: new rule: run, read the error, try once to fix it, then ask.

### Results
- Greedy generation always gives "a": it's deterministic, the same input gives the same output.
- Sampled names: etranan, alali, jaha, but also mahnaheliferariyinnarviri and ccrosseeox.

### What I understood
Sampling is better than greedy because the names are different every time, but they still don't mean anything.
The model needs context: it only looks at one letter before, so it doesn't know how long the name already is. Looking at more letters gives better predictions. That's why the next models look at 3 letters (MLP) and then the whole text (GPT).

### Clip
clips/week01_day4_name_generation.mov

---

## Week 1 – Day 5: classes (vector.py)

### What I built
`Vec2` with `__init__`, `__repr__`, `length()`, `__add__` and `__mul__`.

### Obstacles
1. Methods returning strings instead of vectors
   - What happened: `__add__` and `__mul__` returned an f-string like "Vec2(4, 6)". The print looked perfect, but it was a string: no .length(), no chaining.
   - Time lost: 5-10 minutes
   - What fixed it: returning a real object, `Vec2(self.x + other.x, self.y + other.y)`, and adding tests that check `type(c) == Vec2`.

### What I understood
- `self` is the object before the dot: `v.length()` is really `Vec2.length(v)`.
- `a + b` is really `a.__add__(b)`, so a class can decide what + means.
- `assert` tests are better than reading output by eye: right-looking output can still be the wrong thing.

---

## Week 1 – Day 6: Vec2 complete + Tracked (vector.py, tracked.py)

### What I built
- `Vec2`: `__rmul__`, `__eq__`, `__neg__`, `__sub__`, all built on top of `__add__` and `__mul__`.
- `Tracked`: a number that remembers its parents and the operation that made it.

### Obstacles
1. RecursionError with -self
   - What happened: I wrote `return -self` inside `__neg__`. But -self calls `__neg__`, so it called itself forever.
   - Time lost: 5-10 minutes
   - What fixed it: `return self * -1`. There has to be a bottom layer (`__add__`, `__mul__`) that does the real work, and everything else reuses it without going in a circle.
2. The untested __repr__
   - What happened: every method with a test was correct. The only one without a test, `__repr__`, was missing a parenthesis and the quotes.
   - Time lost: 5-10 minutes
   - What fixed it: adding `assert repr(d) == "Tracked(value=20, op='*')"` and using `{self.op!r}`.

### The computation graph
d = (a + b) * c, with a=2, b=3, c=4:

            d (20, '*')
           /          \
     e (5, '+')      c (4)
      /     \
   a (2)   b (3)

### What I understood (chain rule by hand)
If a goes up by 1, e goes up by 1, then d goes up by the value of c (4).
If c goes up by 1, d goes up by the value of e (5).
b has the same effect as a (4).
So the sensitivities are a: 4, b: 4, c: 5. In Week 4, backward() must find these same values: they're my first test.

### Clip / picture
Photo of the hand-drawn tree.


## Week 1 – Summary

### What I built
- stats.py: reads names.txt and finds the shortest and longest names and the most common first letters.
- bigrams.py: counts every pair of letters, then generates new names by picking the next letter at random, weighted by the counts.
- vector.py: a Vec2 class where +, *, - and == work. In Python, a + b is really a.__add__(b), so a class decides what + means.
- tracked.py: a Tracked number that remembers its parents and the operation that made it, a computation graph. By hand, I found that in d = (a + b) * c, if a goes up by 1, d goes up by 4 (the chain rule). Week 4 makes this automatic.
- final_trigrams.py (final test, 30 min): the same generator with 2 letters of context.

### Why a model needs context
A model needs context to see the past. With 1 letter (bigrams) I got names like "mahnaheliferariyinnarviri". With 2 letters (trigrams) I got "son", "roy" and "valaiden". But it still makes "shettainnetakorjane", because it can only see two letters back, so it doesn't know the name is already 15 letters long.




---

# Week 2 – NumPy

## Days 1-2: stoi/itos and the count matrix N (bigram_np.py)

### What I built
- `stoi` / `itos`: characters to numbers and back, built from the data with `set` + `sorted` + `enumerate(..., 1)`, with "." at 0.
- `N`: a 27x27 array of bigram counts. Row = first character, column = second character.
- `bigram_counts.png`: N as an image with letters on both axes.

### Obstacles
1. Filling N
   - What happened: I tried `N[0, i] = stoi[i]`, which crashes with KeyError: 0. stoi turns letters into numbers, not numbers into letters.
   - Time lost: 5-10 minutes
   - What fixed it: N is my Week 1 bigram dict in grid form: `N[stoi[letter1], stoi[letter2]] += 1` inside the same two loops.
2. Axis labels
   - What happened: I passed `itos.keys()` (the numbers) as labels, then tried a `key=` argument that xticks doesn't have.
   - Time lost: 5-10 minutes
   - What fixed it: building the list first and printing it: `[itos[x] for x in range(27)]`.
3. Rows vs columns
   - What happened: I read the "." column as the first letters. It's the opposite: row = first character, column = second.
   - What fixed it: the "." row = most common first letters, the "." column = most common last letters.

### What I understood
- Indexes start at 0: `A[1, 2]` is the 2nd row, 3rd column.
- In `sum(axis=...)`, the axis you name is the one that disappears. `keepdims=True` keeps it with size 1.
- `N[0, 0]` is 0 because the pair ".." never happens.

## Days 3-4: probabilities and sampling

### What I built
- `P = N / N.sum(axis=1, keepdims=True)`: each row divided by its own total, so each row sums to 1.
- `sample_next(ix)` with `rng.choice(27, p=P[ix])`, and a generator with a seed (`np.random.default_rng(42)`): same seed, same names.

### Obstacles
1. Integer division and the wrong shape
   - What happened: I wrote `N // N.sum(axis=1)`. `//` drops the decimals, and without keepdims the shape (27,) divides each column by a row total.
   - Time lost: 5-10 minutes
   - What fixed it: `/` and `keepdims=True`. The assert `np.allclose(P.sum(axis=1), 1)` catches the wrong shape. A shape check can't, because the wrong P is also (27, 27).
2. Infinite generation loop
   - What happened: `sample_next` returns a number, and I compared it with the string ".". `0 == "."` is False, so it never stopped.
   - Time lost: 5-10 minutes
   - What fixed it: comparing with 0, the index of ".".

### What I understood
- Square matrices hide the broadcasting bug: (27, 27) / (27,) runs without error but divides columns instead of rows.
- After "q", there's a 76% chance of "u": the matrix learned "qu" on its own.
- Rare letters like q and x look dark in P but pale in N: P is relative to each row, N is absolute counts.
- The Week 1 dict and the Week 2 matrix give the same quality: same counts, same sampling. NumPy is just faster.

## Days 5-6: the loss and smoothing

### What I built
- `compute_loss(P)`: the average negative log-likelihood over all 228,146 pairs.
- `name_loss(name, P)`: the same for one name.
- `smooth(N, k)`: adds k to every count before normalizing.

### Results
| Model | Loss | Perplexity (exp of loss) |
| --- | --- | --- |
| Uniform (1/27 everywhere) | 3.296 | 27 |
| Bigram | 2.454 | about 11.6 |
| Bigram, smoothing k = 1 | 2.4546 | about 11.6 |

**Baseline: 2.454.** My Week 5 neural network must reach it, and my Week 6 model must beat it.

Smoothing:
| k | Loss |
| --- | --- |
| 0 | 2.4540 |
| 1 | 2.4546 |
| 10 | 2.4621 |
| 100 | 2.5375 |
| 1000 | 2.8523 |
| 100000 | 3.2837 |

### Obstacles
1. The `lette1` typo
   - What happened: a typo in the for line made the loop reuse `letter1` from the previous loop (the last pair of "emma", so always "a"). Loss 3.23 instead of 2.454, no error.
   - Time lost: 5-10 minutes
   - What fixed it: fixing the typo, an assert with the expected value, and putting the loop in a function so variables can't leak.
2. `N += k` inside smooth
   - What happened: NumPy arrays aren't copied when passed to a function. `+=` changed my real N permanently.
   - Time lost: 5-10 minutes
   - What fixed it: `S = N + k` creates a new array. Plus `assert N.sum() == 228146` after calling smooth.

### What I understood
- Loss: multiply the probabilities of what really happened, take the log so the product becomes a sum, flip the sign so lower is better, and average.
- `-log(p)`: p = 1 costs 0, p = 0.01 costs 4.6, p = 0 costs infinity. The more confidently wrong, the higher the cost.
- `np.log` is the natural log (base e), not base 10.
- In "emma", the most expensive pair is "mm" (probability 0.025): a double m is rare.
- Perplexity: the uniform model hesitates between 27 characters, the bigram between about 12. One letter of context cuts the uncertainty by more than half.
- "andrejq" gives inf because `N[j, q] = 0`: the model says impossible. One impossible pair makes the whole loss infinite.
- Smoothing: I gain "nothing is impossible", and I lose accuracy, because probabilities get pulled toward uniform. k = 1 costs almost nothing. A huge k brings the model back to uniform (3.296).
- An average of averages is only correct if every group has the same size. To combine groups, keep totals and counts and divide once.
- Testing a new function on a case where I already know the answer: `smooth(N, 0)` must equal P.