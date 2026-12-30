"""Module 0 challenge: help the keyword search find more right lines.

The search works like p3a: it picks the help desk line that has the most words of the question.
This file asks it 12 questions whose right line we already know, and counts how many it gets right.

1. skip_words: words the search should ignore, because they match almost every line.
   Example: skip_words = ["hai"]
2. same_words: each key is a spelling to change, and its value is the word to use instead.
   Example: same_words = {"chaay": "chai"}
   Write every word in small letters, one word each, inside quotes.
3. Save the file and run it: the Run button in VS Code, or  python check.py
"""

skip_words = []
same_words = {}

faq = [
    "Library subah 9 baje khulti hai aur raat 8 baje band hoti hai.",
    "Fees jama karne ki aakhri tareekh 15 March hai.",
    "Canteen mein chai 10 rupaye ki milti hai.",
    "Wifi ka password office se milta hai.",
    "Library card banane ke liye 2 photo chahiye.",
    "Hostel ka gate raat 10 baje band hota hai.",
]

answers = {
    "Library kab khulti hai?": 0,
    "Fees kab tak jama karni hai?": 1,
    "Chai kitne ki hai?": 2,
    "Wifi ka password kahan milega?": 3,
    "Library card ke liye kya chahiye?": 4,
    "Hostel kab band hota hai?": 5,
    "Chaay ka rate kya hai?": 2,
    "Wi-fi chalane ke liye kya chahiye?": 3,
    "Laibrary ka time kya hai?": 0,
    "Tea ka price kya hai?": 2,
    "Photo kitni chahiye?": 4,
    "Raat ko gate kab lagta hai?": 5,
}


def problems_in(skip, same):
    if type(skip) != list:
        return ["skip_words must be a list, like [\"hai\", \"ka\"]"]
    if type(same) != dict:
        return ["same_words must be a dictionary, like {\"chaay\": \"chai\"}"]
    problems = []
    words = list(skip) + list(same.keys()) + list(same.values())
    for word in words:
        if type(word) != str:
            problems.append(f"{word} is not inside quotes: write every word as a string")
        elif word != word.lower():
            problems.append(f"'{word}' has a capital letter: write every word in small letters")
        elif len(word.split()) != 1:
            problems.append(f"'{word}' should be exactly one word")
        elif word != word.strip():
            problems.append(f"'{word}' has a space inside the quotes: remove it")
        else:
            for mark in "?.,!":
                if mark in word:
                    problems.append(f"'{word}' has a {mark} in it: the search removes {mark} from every text, so leave it out")
    return problems


def to_words(text, skip, same):
    small = text.lower()
    for mark in "?.,!":
        small = small.replace(mark, "")
    words = []
    for word in small.split():
        word = same.get(word, word)
        if word not in skip:
            words.append(word)
    return words


def match_count(q_words, line, skip, same):
    line_words = to_words(line, skip, same)
    count = 0
    for word in q_words:
        if word in line_words:
            count = count + 1
    return count


def search(question, skip, same):
    q_words = to_words(question, skip, same)
    best_line = None
    best_count = 0
    for i in range(len(faq)):
        count = match_count(q_words, faq[i], skip, same)
        if count > best_count:
            best_count = count
            best_line = i
    return best_line


def score(skip, same, show):
    right = 0
    for question in answers:
        found = search(question, skip, same)
        if found == answers[question]:
            right = right + 1
            if show:
                print("   right ", question)
        elif show:
            if found is None:
                print("   WRONG ", question.ljust(36), "found: no line")
            else:
                print("   WRONG ", question.ljust(36), "found:", faq[found])
    return right


problems = problems_in(skip_words, same_words)
if problems:
    print("Fix these first:")
    for problem in problems:
        print("  -", problem)
else:
    before = score([], {}, False)
    print("skip_words:", skip_words)
    print("same_words:", same_words)
    print()
    right = score(skip_words, same_words, True)
    print()
    print("Right:", right, "out of", len(answers), "| before your changes:", before)
    if skip_words == [] and same_words == {}:
        print("This is the search from p3a. Now fill in skip_words and same_words, save, and run it again.")
    elif right > before:
        print("Challenge done: your changes helped the search.")
        print("In the comments, post your skip_words, same_words and your score.")
    else:
        if right < before:
            print("Fewer right than before: one of your words hides a word that the search needed.")
        else:
            print("Not yet: no more right than before.")
        print("Look at each WRONG line: which words matched there, and which word is spelled differently?")
