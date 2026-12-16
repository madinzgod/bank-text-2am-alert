import os

# 2 A.M. bank text: the account speaks, dry and specific.
text = (
    "It's 2 A.M. Balance: $3.17. Purchase: an $899 kayak. You live "
    "in a studio. I'm not judging - I'm just the account that has "
    "to store both of you now."
)

assert 1 <= len(text) <= 179, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
