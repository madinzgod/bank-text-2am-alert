import os

# 2 A.M. bank text: the account speaks, dry and specific.
text = (
    "2 A.M. alert: $899 kayak, balance $3.17, home: one studio, "
    "no river. I'm your account - where exactly am I supposed to "
    "put this thing?"
)

assert 1 <= len(text) <= 179, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
