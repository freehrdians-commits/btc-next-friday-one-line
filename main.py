import os

# One exact, checkable number for Friday, Dec 18, 2026, plus the single
# mechanism behind it: washed-out positioning forcing short covering.
# Kept under the 160-character gate; no range, no second direction.
ENTRY = (
    "BTC $49,850 on Friday, Dec 18: positioning is washed out after $10B+ "
    "of Q4 long liquidations, so crowded shorts cover into thin year-end liquidity."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
