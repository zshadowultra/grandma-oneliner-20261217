"""Entry for make.fun bounty u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e."""
import os

ENTRY = "Grandpa hid my good scissors in 1987, so I wrap his Christmas gift in 43 layers of tape. Patience is a virtue, dear."


def main():
    # Gate: one line, 1-120 characters, UTF-8 text.
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert ENTRY.strip()
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
