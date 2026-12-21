import os

LINE = (
    "Sorry, my 6:30 alarm buzzed on the mattress, so I patted it like "
    "a crying baby till it settled — then we both fell asleep."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
