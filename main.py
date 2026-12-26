import os

ENTRY = (
    "Simmer 500ml dashi with shiitake 8 min, add 2 tbsp soy, 1 tbsp mirin "
    "and sesame oil, cook wavy noodles 3 min, top with corn, nori, scallion "
    "and a 6.5-min egg, melt 10g butter last in gold pools."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
