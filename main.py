import os

ENTRY = (
    "If Wi-Fi dies in our meeting, I'll present the 47-slide deck with "
    "shadow puppets; my boss finally approves the budget just to make "
    "the rabbit stop."
)


def main():
    # Treat a blank or whitespace-only override the same as unset, so a
    # misconfigured runner still lands in the default output directory.
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = configured or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
