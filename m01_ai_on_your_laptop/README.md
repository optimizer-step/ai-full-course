# Module 1 · AI on your laptop

Video: [paste the video link]

## What you build

- **m1:** call a local LLM (qwen3.5:4b) from Python with `ollama.chat()`, and measure how fast it writes, in tokens per second.
- **m2:** a fair myth test, "AI is a calculator": 10 multiplications, fixed in advance and scored by Python.
- **m3:** a next-word machine from scratch, with a dictionary, `Counter` and `random.choice`, trained on 20 words.

Run the cells in order, starting with m1a. The m1 and m2 cells need Ollama running with qwen3.5:4b. The m3 cells need no model at all.

## Challenge

`check.py` holds the same next-word machine as m3e, and an empty string, `my_sentences`, at the top. From `tum` the machine writes 4 more words, and `check.py` lists every sentence it can write that way. Right now that is 3 sentences, and 2 of them are new.

1. Add one or two sentences to `my_sentences`, so that the machine can write more than 2 new sentences. Put both inside the one pair of quotes, on one line, in small letters, like `line1` in m3a. Each sentence: `tum` or `main`, two words, `ho` or `hoon`, then a full stop with a space on both sides.
2. Save the file and run it: the Run button in VS Code, or `python check.py` in a terminal in this folder. It needs no packages and no model.
3. Last step: how many of the new sentences are correct Hindi?

Hint: one word can join two sentences. Your own sentences are part of the text now, so if one starts with `tum`, it shows up as "copied from the text".

In the video's comments, post your sentences, how many new sentences you got, and how many of those are correct Hindi.
