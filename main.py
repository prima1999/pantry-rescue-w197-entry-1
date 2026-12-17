import os

LINES = [
    "MIDNIGHT TUNA-CHILLI PASTA - serves 1, ready in 12 minutes",
    "Cupboard: 90 g spaghetti, 1 tbsp olive oil, 2 garlic cloves sliced, 1/2 tsp chilli flakes, one 145 g can tuna in oil, drained, 80 g frozen peas, 1 tsp lemon juice, 2 tbsp grated parmesan, salt, pepper.",
    "1. Boil pasta in 1 litre water + 1 tsp salt; peas in for the last 2 minutes. Save 150 ml pasta water, drain.",
    "2. Meanwhile warm oil on low; garlic 1 minute, pale gold only (brown = bitter), chilli flakes 10 seconds.",
    "3. Add pasta, peas, tuna, 100 ml saved water. Toss on medium 1 minute until glossy; more water 1 tbsp at a time if dry.",
    "4. Off heat: lemon, parmesan, 1/4 tsp salt, lots of pepper. Taste - lemon if heavy, salt if flat.",
    "Pro tip: tuna last, never fried alone - it stays in juicy flakes, not grey dry strings.",
    "Swaps: sweetcorn for peas, nutritional yeast for parmesan. Eat from the pan, lights low.",
]


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
