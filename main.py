"""Sleepy owl barista pouring its first, crooked-heart latte."""
import os, shutil
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "owl.png")
assert os.path.getsize(src) <= 1048576  # gate: at most 1 MiB
os.makedirs("/output", exist_ok=True)
shutil.copyfile(src, "/output/entry.png")
