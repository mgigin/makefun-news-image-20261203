import os
import shutil


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(base_dir, "entry-top3-58.png")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(base_dir, "output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()


def _entry_name():
    return "entry.png"
