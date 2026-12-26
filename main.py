# One-line entry: writes the alarm clock excuse to /output/entry.txt
import os
line = "Sorry I didn't ring — I was in a meeting with your dreams, and they voted to extend the session."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
