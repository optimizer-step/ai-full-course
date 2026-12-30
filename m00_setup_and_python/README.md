# Module 0 · A free AI setup, and the Python this course uses

Video: [paste the video link]

## What's here

- `m00_setup_and_python.ipynb`: the notebook from the video.
- `setup_check.py`: checks Python, the ollama package, the Ollama app and the model. Then it asks the model one short question and prints how fast it writes, in tokens per second, and how much of the model sits on the GPU.
- `check.py`: the challenge.

## What you build

- **s1:** install every package the course needs, from inside the notebook (`%pip install -r ../requirements.txt`), then run the setup check (`%run setup_check.py`).
- **p1 to p4:** a keyword search for a college help desk, in plain Python. `to_words()` cleans a text and cuts it into words, `match_count()` counts how many of the question's words a line has, and `search()` keeps the line with the most. A dictionary of right answers, written before the search runs, scores it: 6 of 8.

Only s1b needs Ollama. The p cells need no model.

## Challenge

`check.py` holds the same search, and 12 questions whose right lines are written in advance. Right now it gets 8 of them right.

1. Fill in `skip_words`, a list of words the search should ignore, and `same_words`, a dictionary whose keys are spellings to change and whose values are the words to use instead, like `{"chaay": "chai"}`. Small letters, one word in each string, every word inside quotes (a `NameError` means a word has no quotes).
2. Save the file and run it: the Run button in VS Code, or `python check.py` in a terminal in this folder. It needs no packages and no model.
3. The goal: more than 8 right. Hint: read each WRONG line. Which words matched there, and which word is spelled differently?

In the video's comments, post your `skip_words`, your `same_words` and your score.
