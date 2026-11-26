import os

# The funniest one line a talking elevator could say: the passenger mashes
# every floor button like a piano, so the elevator answers with revenge —
# a one-way trip to the basement. 95 chars, one line, no trailing newline.
ENTRY = "You pressed every floor button like a piano. I am not a piano. I am taking you to the basement."

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
