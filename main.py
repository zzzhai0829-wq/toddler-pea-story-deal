import os

# Final: one-to-one pea-for-story exchange rate, justified by toddler
# logic — stories shrink when read fast. 112 characters (gate: 120 max).
LINE = (
    "Three peas, three stories, Mama — that's fair, 'cause peas are "
    "little and stories get little when you read fast."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
