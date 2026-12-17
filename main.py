import os

ENTRY = """MIDNIGHT CHILI-CRISP PEANUT NOODLES (10 minutes, 1 bowl)
Ingredients: 100 g any dry noodles, 2 tbsp peanut butter, 1 tbsp soy sauce, 2 tsp black or rice vinegar, 1 tsp sugar, 1-2 tsp chili crisp, 1 small garlic clove grated (or 1/2 tsp powder), 60 ml hot noodle water, cucumber or spring onion if you have it.
Ratio to remember: 2 peanut : 1 soy : 2/3 vinegar : 1/3 sugar.
Method:
1. Noodles into boiling water; cook 1 minute shy of the packet time.
2. While they cook, whisk everything else except the water in your eating bowl - it will look stiff and wrong.
3. Add 60 ml starchy noodle water a splash at a time, whisking until it turns glossy and pourable.
4. Drain noodles, do not rinse, drop straight in and toss 30 seconds until every strand is coated.
5. Top with cucumber or a jammy egg if you have one; taste before salting.
Pro tip: too thick? One spoon of noodle water, not oil - starch brings back the silk."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
