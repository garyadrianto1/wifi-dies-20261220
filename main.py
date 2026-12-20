import os

ENTRY = "When the Wi-Fi dies, my family emerges from their rooms like villagers after a storm and we have to remember each other's names."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


# Writability guard: fall back to cwd if output dir is not writable.
import os as _os

_out_dir = _os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
try:
    _os.makedirs(_out_dir, exist_ok=True)
    with open(_os.path.join(_out_dir, "entry.txt"), "w", encoding="utf-8"):
        pass
except OSError:
    _os.environ["MAKEFUN_OUTPUT_DIR"] = _os.getcwd()

if __name__ == "__main__":
    main()
