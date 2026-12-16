import os

TEXT = """Guests in 20 minutes: save the soup
1. Stir in 250ml hot water; simmer 2 minutes, taste.
2. Add 150g potato in 1cm dice and 100g frozen peas; simmer 10 minutes.
3. Off the heat, stir in 60ml milk, 1 tsp lemon juice and 1/2 tsp sugar.
4. Rest 2 minutes, taste; add lemon 1/2 tsp at a time only if still harsh. Serve at once.
Why it works: dilution lowers salt per spoon; potato and peas add unsalted bulk, while milk, acid and sugar soften salt's edge."""
CAP = 780

assert TEXT.isascii(), "entry must be ASCII"
assert len(TEXT) <= CAP, f"entry is {len(TEXT)} chars, cap is {CAP}"
assert len(TEXT.split()) <= 120, f"entry is {len(TEXT.split())} words, cap is 120"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="ascii", newline="") as f:
    f.write(TEXT)

with open("/output/entry.txt", "r", encoding="ascii", newline="") as f:
    assert f.read() == TEXT, "round-trip mismatch"

print(TEXT)
print(f"{len(TEXT)} chars, {len(TEXT.encode('ascii'))} bytes, {len(TEXT.split())} words, cap {CAP}")
