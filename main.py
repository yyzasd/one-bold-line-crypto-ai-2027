import os

TEXT = (
    "By late 2027 an S&P 500 treasurer will delegate a $10M wallet to an AI agent "
    "that parks idle cash in tokenized T-bills and pays other agents in stablecoins, "
    "audited monthly, approved never."
)
assert 1 <= len(TEXT) <= 200


def main() -> None:
    out = "/output" if os.access("/output", os.W_OK) else "output"
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
