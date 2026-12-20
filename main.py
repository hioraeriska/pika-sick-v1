# One-line sick-day excuse entry.
import os


def main() -> None:
    line = (
        "My fever hit 102.4, so Dana promoted my cough: "
        "it answered the 9 a.m. call, led standup, and wants a raise."
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
