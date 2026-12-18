import os

LINE = "Grandma pocketed the escape-room key at minute 4, then negotiated our release for two slices of pie and a ride home."


def write_to(path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    targets = []
    env_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(".", "output", "entry.txt"))

    for target in targets:
        try:
            write_to(target)
        except Exception:
            pass


if __name__ == "__main__":
    main()
