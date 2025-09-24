import random
from collections import Counter

# Simulate the multiplier distribution from the config (fun values)
mult_values = {
    1: 91.5,  # No multiplier (most common)
    2: 6,     # Common
    3: 1.5,   # Uncommon
    5: 0.5,   # Rare
    10: 0.3,  # Very rare
    20: 0.1,  # Extremely rare
    50: 0.05, # Ultra rare
    100: 0.05 # Ultra rare
}

def get_random_outcome(distribution):
    """Simulate the get_random_outcome function"""
    total_weight = sum(distribution.values())
    rand_val = random.uniform(0, total_weight)
    cumulative = 0
    for value, weight in distribution.items():
        cumulative += weight
        if rand_val <= cumulative:
            return value
    return 1  # fallback

# Test 1000 wild assignments
results = []
for _ in range(1000):
    mult = get_random_outcome(mult_values)
    results.append(mult)

# Count the results
counter = Counter(results)
print("Multiplier distribution from 1000 wild assignments:")
for mult, count in sorted(counter.items()):
    percentage = (count / 1000) * 100
    print(f"  {mult}x: {count} times ({percentage:.2f}%)")

# Check for high multipliers
high_mults = [r for r in results if r > 10]
print(f"\nHigh multipliers (>10x): {len(high_mults)} out of 1000 ({len(high_mults)/10:.1f}%)")
if high_mults:
    print(f"  Highest multiplier found: {max(high_mults)}x")
    print(f"  Average of high multipliers: {sum(high_mults)/len(high_mults):.1f}x") 