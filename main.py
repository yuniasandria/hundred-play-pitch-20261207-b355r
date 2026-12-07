import os

PITCH = """Name: Grandma's Wi-Fi
Hook: You are tech support for one grandma whose Wi-Fi dies exactly when her shows get good, and she has your number on speed dial.
Core loop: In the first 30 seconds you unplug the router, count to 10 out loud, and talk her through finding the blinking light.
Why replay: 40 gadgets, 25 error messages, and 1 cat that sits on the router shuffle every call, so the fix is never the same twice; get her through a whole season finale without a dropout and she finally stops calling you 'the internet boy'."""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"

os.makedirs(OUTPUT_DIR, exist_ok=True)
with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(PITCH + "\n")

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")
except OSError:
    pass

print("entry.txt written")
