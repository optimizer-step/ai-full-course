"""Module 0: is this laptop ready for the AI Full Course?

Run it from the Module 0 notebook (cell s1b), or in a terminal in this folder:
    python setup_check.py
It checks Python, the ollama package, the Ollama app and the model.
Then it asks the model one short question and measures how fast it writes.
"""
import platform
import sys

MODEL = "qwen3.5:4b"
SETTINGS = {"num_ctx": 4096, "temperature": 0, "seed": 42}
QUESTION = "Give 3 short tips for learning Python."


def check():
    version = platform.python_version()
    if sys.version_info < (3, 10):
        print("1. Python", version, "is too old: install Python 3.10 or newer.")
        return False
    print(f"1. Python {version}: ok")

    try:
        import ollama
    except ImportError:
        print("2. The ollama package is missing. Run cell s1a, or in a terminal in the course folder:")
        print("   python -m pip install -r requirements.txt")
        return False
    print("2. ollama package: ok")

    try:
        downloaded = ollama.list()
    except ConnectionError:
        print("3. Python can't reach the Ollama app. Start Ollama, then run this again.")
        return False
    print("3. Ollama app: running")

    names = [m.model for m in downloaded.models]
    if MODEL not in names:
        print("4.", MODEL, "is not downloaded yet. In a terminal, run:")
        print("   ollama pull", MODEL)
        return False
    print("4. Model downloaded:", MODEL)

    print()
    print("Question:", QUESTION)
    message = {"role": "user", "content": QUESTION}
    try:
        reply = ollama.chat(model=MODEL, messages=[message], think=False, options=SETTINGS)
    except ollama.ResponseError as error:
        print("5. The model didn't answer:", error)
        print("   Update Ollama to its newest version and close other heavy apps, then run this again.")
        return False
    print(reply.message.content)
    print()

    seconds = reply.eval_duration / 1_000_000_000
    speed = reply.eval_count / seconds
    print("Speed:", round(speed, 1), "tokens per second")

    for running in ollama.ps().models:
        if running.model == MODEL:
            gb = running.size / 1_000_000_000
            on_gpu = running.size_vram / running.size * 100
            print(f"Memory: {round(gb, 1)} GB, {round(on_gpu)}% of it on the GPU")
            if on_gpu == 0:
                print("No GPU in use: the model runs on the CPU. Slower, but it works.")
            elif on_gpu < 100:
                print("Part of the model is on the CPU, which slows it down.")
                print("Close other apps that use the GPU, then run this again.")
                print("If it stays like this, the GPU's memory is smaller than the model: slower, but it works.")
    return True


if check():
    print()
    print("READY: this laptop can run the course.")
