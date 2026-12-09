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

### What clicked today
I'm faster at writing Python and I know the syntax better.

### Clip / picture
clips/week01_stats_output.mov: writing the last two lines and the output.




## Week 1 – Day 3: bigrams.py

### Obstacles
1. Wrong counts: typo in the .get() key
   - What happened: I wrote `.get((letter1, letter1), 0)` instead of `(letter1, letter2)`, so each pair was counted on top of another pair's count. Pairs like "nq" showed 1,862.
   - Time lost: ___
   - What fixed it: reading the numbers and noticing they made no sense, then comparing the key on each side of the =.
2. Missing start/end markers
   - What happened: I zipped the raw name instead of ".name.", so no pair contained "." (575 pairs instead of 627).
   - Time lost: ___
   - What fixed it: building `padded = "." + name + "."` before zipping.
3. Nested unpacking
   - What happened: I tried `for l1, l2 in pair`, which loops over the pair one character at a time and crashes with ValueError.
   - Time lost: ___
   - What fixed it: unpacking in the for line itself: `for (letter1, letter2), number in ...`

### What the top pairs tell me
___ (1-2 lines: what the pairs ending in "." mean, and which letter a model will predict most)

### Habit learned
Check a result two independent ways: `sum(bigram_counts.values())` and `sum(len(name) + 1 for name in names)` both give 228,146.

## Week 1 – Days 1-3 review (review.py, 43 min)

### Bug that worked by luck
`maximum = list(name_length.keys())[-1]` gave the right answer only by chance.
Why it was fragile: ___
Why `max(name_length)` is safe: ___

### Formulas
- Bigrams per name: n + 1
- Trigrams per name: n (a window of 3 fits n + 2 - 2 times in ".name.")


## Week 1 – Day 4: first predictions (bigrams.py)

### What I built
- `most_likely_next(letter)`: returns the character that most often follows a letter.
- `generation()`: builds a name by always taking the most likely next letter (greedy).
- `sample_next(letter)` + `generate_sampled()`: picks the next letter at random, weighted by the bigram counts.

### Obstacles
1. The while loop never ran
   - What happened: the loop checked "is the last letter a dot?" before adding anything, and the name started with a dot, so the condition was false from the start and it returned ".".
   - Time lost: 5 minutes
   - What fixed it: `while True:` and `break` when the next letter is ".", so the check happens after picking a letter.
2. random.choices arguments
   - What happened: I passed the pairs (`.items()`) instead of the letters, put the weights list inside another list, and once passed the counts as the options.
   - Time lost: ___
   - What fixed it: options = `list(matched.keys())` (the letters), weights = `list(matched.values())` (the counts), in the same order.
3. Sending code without running it
   - What happened: I sent 3 versions of `sample_next` that I hadn't run. Each error would have shown up in 2 seconds.
   - Time lost: ___
   - What fixed it: new rule: run, read the error, try once to fix it, then ask.

### Results
- Greedy generation always gives "a": it's deterministic, the same input gives the same output.
- Sampled names: etranan, alali, jaha, but also mahnaheliferariyinnarviri and ccrosseeox.

### What I understood
Sampling is better than greedy because the names are different every time, but they still don't mean anything.
The model needs context: it only looks at one letter before, so it doesn't know how long the name already is. Looking at more letters gives better predictions. That's why the next models look at 3 letters (MLP) and then the whole text (GPT).

### Clip
clips/week01_day4_name_generation.mov