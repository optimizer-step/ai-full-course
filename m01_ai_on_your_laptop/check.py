"""Module 1 challenge: give the next-word machine new sentences to mix.

The machine works like m3e: from tum it writes 4 more words.
This file lists every sentence it can write that way, ending on a full stop.

1. Write one or two sentences in my_sentences below: in small letters,
   inside the one pair of quotes, on one line.
   Each sentence: tum or main, then two words, then ho or hoon, then a full stop.
   Put a space on both sides of every full stop, as in m3a.
2. Save the file and run it: the Run button in VS Code, or  python check.py
"""

my_sentences = ""

line1 = "main chai peeta hoon . main coffee peeta hoon ."
line2 = "tum chai peete ho . main chai banata hoon ."
before = line1 + " " + line2


def problems_in(sentences):
    if type(sentences) != str:
        return ["write your sentences as one string inside quotes, like line1, not as a list"]
    words = sentences.split()
    problems = []
    for word in words:
        if word != word.lower():
            problems.append(f"'{word}' has a capital letter: write every word in small letters")
        if "." in word and word != ".":
            problems.append(f"'{word}' has a full stop stuck to it: put a space on both sides of the full stop")
    if words and "." not in words[-1]:
        problems.append("the last sentence has no full stop at the end")
    if problems:
        return problems
    sentence = []
    count = 0
    for word in words:
        sentence.append(word)
        if word == ".":
            count = count + 1
            shown = " ".join(sentence)
            if len(sentence) != 5:
                problems.append(f"'{shown}' has {len(sentence)} words, full stop included: use 5")
            elif sentence[0] not in ["tum", "main"]:
                problems.append(f"'{shown}' should start with tum or main")
            elif sentence[3] not in ["ho", "hoon"]:
                problems.append(f"'{shown}' should have ho or hoon just before the full stop")
            sentence = []
    if count > 2:
        problems.append(f"you wrote {count} sentences: the challenge allows 2")
    return problems


def next_word_table(text):
    words = text.split()
    next_words = {}
    for i in range(len(words) - 1):
        current = words[i]
        following = words[i + 1]
        if current not in next_words:
            next_words[current] = []
        next_words[current].append(following)
    return next_words


def every_sentence_from_tum(next_words):
    sentences = [["tum"]]
    for step in range(4):
        longer = []
        for sentence in sentences:
            last = sentence[-1]
            for word in sorted(set(next_words[last])):
                longer.append(sentence + [word])
        sentences = longer
    finished = []
    for sentence in sentences:
        if sentence[-1] == ".":
            finished.append(" ".join(sentence))
    return finished


def count_new(sentences, source):
    new = 0
    for line in sentences:
        if line not in source:
            new = new + 1
    return new


problems = problems_in(my_sentences)
if problems:
    print("Fix these first:")
    for problem in problems:
        print("  -", problem)
else:
    mine = " ".join(my_sentences.split())
    text = before + " " + mine
    old_sentences = every_sentence_from_tum(next_word_table(before))
    old_new = count_new(old_sentences, before)
    sentences = every_sentence_from_tum(next_word_table(text))
    new = count_new(sentences, text)

    if mine == "":
        print("No sentences of yours yet: this is the machine from m3a.")
    else:
        print("Your sentences:", mine)
    print()
    print("Starting from tum, the machine can write", len(sentences), "different sentences:")
    for line in sentences:
        if line in text:
            print("  ", line.ljust(26), "copied from the text")
        else:
            print("  ", line.ljust(26), "NEW, never in the text")
    print()
    print("New sentences:", new, "| before your sentences:", old_new)
    if mine == "":
        print("Now add your sentences above, save, and run it again.")
    elif new > old_new:
        print("Challenge done: your sentences gave the machine new ways to mix.")
        print("Last step: how many of the NEW sentences are correct Hindi?")
        print("In the comments, post your sentences, how many NEW sentences you got,")
        print("and how many of those are correct Hindi.")
    else:
        print("Not yet: no new mixes. Hint: one word can join two sentences.")
