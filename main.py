import os
TEXT = "I told my code a joke about recursion. It laughed, then laughed, then laughed — I'm still waiting for it to stop."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
