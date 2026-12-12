import os

# Router's own voice, concrete details (device count, antennas, microwave
# interference, blinking light), one spoken line well under 200 characters.
LINE = (
    "I didn't drop you — I fainted: 63 devices, two antennas, and the "
    "neighbour's microwave screaming on my channel is a lot for one "
    "blinking light."
)
assert 1 <= len(LINE) <= 200


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
