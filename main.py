import os

# 2 A.M. bank text: the account speaks, dry and specific.
text = (
    "2:04 A.M. You bought an $899 kayak, leaving me at $3.17. You "
    "live in a studio. I'm your bank account, and the kayak now "
    "has more room than your savings."
)

assert 1 <= len(text) <= 179, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
