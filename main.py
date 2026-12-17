"""Write the one-line entry for the make.fun 'works on my machine' bounty."""

import os

ENTRY = (
    "It works on my machine because my machine has the undocumented .env, "
    "three global packages, and a node_modules folder older than the project itself.\n"
)


def main():
    assert 1 <= len(ENTRY) <= 280
    assert ENTRY.endswith("\n") and ENTRY.count("\n") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
