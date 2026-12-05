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