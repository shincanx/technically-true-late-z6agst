import os

os.environ.setdefault("MAKEFUN_OUTPUT_DIR", ".")

TEXT = "Sorry I'm late: light from my door needed time to get here too, and I'm considerably slower than light."

with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], os.path.basename("entry.txt")), "w") as f:
    f.write(TEXT + "\n")
