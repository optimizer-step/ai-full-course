# AI Full Course: LLMs, RAG and AI Agents from Zero

Code for the Optimizer Step AI Full Course on YouTube, taught in Hindi.

By the last module you will have built, tested and shipped an AI agent on your own laptop. It reads your PDFs, uses tools, and comes with a scorecard that shows how often it is right. Every model runs locally through Ollama, so there is no API key and no bill.

## Modules

| # | Module | Folder |
|---|---|---|
| 0 | A free AI setup, and the Python this course uses | [m00_setup_and_python](m00_setup_and_python) |
| 1 | AI on your laptop: a local LLM, a myth test and a next-word machine | [m01_ai_on_your_laptop](m01_ai_on_your_laptop) |
| 2 | How AI learns: build a learning machine | coming soon |
| 3 | How an LLM writes: temperature and hallucination, measured | coming soon |
| 4 | Prompt engineering myths, tested | coming soon |
| 5 | Reliable JSON from an LLM | coming soon |
| 6 | Embeddings: search by meaning | coming soon |
| 7 | RAG from scratch: chat with your PDF | coming soon |
| 8 | Why RAG fails, and three fixes we measure | coming soon |
| 9 | Give an LLM tools: function calling from scratch | coming soon |
| 10 | Your first AI agent in plain Python | coming soon |
| 11 | AI evals: test your AI app like an engineer | coming soon |
| 12 | Prompt injection and guardrails: attack and defend your own AI | coming soon |
| 13 | Capstone: ship your AI agent app | coming soon |

Live class 1 (2 January 2027) covers Modules 0 and 1 in one notebook: [live_01](live_01).

## Setup

Do these steps once.

1. **Python 3.10 or newer.** On Windows, install the Python install manager from [python.org/downloads](https://www.python.org/downloads/) (it is also in the Microsoft Store), then open a new terminal and run `py install default`. In another new terminal, `python --version` should then show 3.10 or newer (3.15.2 on 5 Dec 2026). A terminal that was open before an install doesn't see it, so open a new one after each install. On a Mac, use the macOS installer from python.org. The notebooks are tested on Python 3.12, and every package in `requirements.txt` has a ready-made Windows file for Python 3.10 to 3.15 (checked 5 Dec 2026).
2. **VS Code** from [code.visualstudio.com](https://code.visualstudio.com/), with two extensions by Microsoft: Python and Jupyter.
3. **Ollama** from [ollama.com/download](https://ollama.com/download). The qwen3.5 models need version 0.17.1 or newer, so if you already have Ollama, install the newest version. Then, in a new terminal, download the model once (about 3.4 GB; it ends with `success`):

   ```
   ollama pull qwen3.5:4b
   ```

   From Module 6 on, the course also uses a small embedding model (about 639 MB):

   ```
   ollama pull qwen3-embedding:0.6b
   ```

4. Download this repo (Code → Download ZIP), unzip it, and open the whole folder in VS Code (File → Open Folder). If VS Code asks whether you trust the authors of the files in this folder, click Yes: otherwise it won't run the code.
5. Open `m00_setup_and_python/m00_setup_and_python.ipynb`, pick your Python as the kernel, and run cell s1a: it installs every package the course needs. Click Restart, then run s1b, the setup check. From a terminal instead, in this folder:

   ```
   python -m pip install -r requirements.txt
   ```

   then `python setup_check.py` inside `m00_setup_and_python`.
6. Each module folder ends with a challenge: change its `check.py`, then run it (the Run button in VS Code, or `python check.py` in that folder).

### If `python` or `pip` doesn't work on Windows

- `python` opens the Microsoft Store, or isn't found: check that the Python install manager is installed. Then open "Manage app execution aliases" from the Start menu and check that the "Python (default)" entries are on; if they already are, switch them off and on again. Then open a new terminal.
- `pip` isn't found: use `python -m pip` instead.
- More fixes: the Troubleshooting table in [Using Python on Windows](https://docs.python.org/3/using/windows.html).

## No GPU?

The model also runs on the CPU alone, more slowly. On our test laptop (an Intel i7-13620H with the GPU switched off) qwen3.5:4b wrote about 12 tokens per second and used about 3.1 GB of memory; with the GPU it wrote 52 to 72. Close other heavy apps before you run the model cells.

## One setting that matters

Every model call in this course sets `num_ctx`, the number of tokens the model holds at once: 4096 for qwen3.5:4b, 2048 for the embedding model. Without it, Ollama may load a model with its full context, which needs far more memory. On our test laptop that pushed most of qwen3.5:4b off the GPU and made it very slow, and the embedding model took 4.6 GB instead of 985 MB. If a cell is slow, run `ollama ps` in a terminal and look at the PROCESSOR column.

## Your numbers will differ

The notebooks ship without outputs. The model's answers and its speed depend on your laptop, your Ollama version and what else is running. Run the cells, then compare your numbers with the ones in the video.
