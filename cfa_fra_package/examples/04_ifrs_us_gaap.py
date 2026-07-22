from cfafra.standards import COMPARISONS, lifo_to_fifo

for comparison in COMPARISONS.values():
    print(comparison.topic)
    print(" IFRS:", comparison.ifrs)
    print(" US GAAP:", comparison.us_gaap)
    print()

print(lifo_to_fifo(1_000, 1_400, 400, 300, 0.30))
