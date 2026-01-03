 # Modules
modules = ["a", "b", "c", "d", "e"]

# Fan_in values
fan_in = [2, 3, 5, 4, 3]

# Fan_out values
fan_out = [1, 4, 3, 1, 2]

# Weighting factors
weights = [0.5, 1.3, 1.2, 0.75, 1.25]

total_if = 0.0

print(f"{'Module':<8}{'Fan_in':<8}{'Fan_out':<10}{'Weight':<8}{'InfoFactor':<12}")
for mod, fi, fo, w in zip(modules, fan_in, fan_out, weights):
    info_factor = (w ** 2) * fi * fo
    total_if += info_factor
    print(f"{mod:<8}{fi:<8}{fo:<10}{w:<8.2f}{info_factor:<12.3f}")

print("-" * 50)
print(f"Total H-K Information Factor: {total_if:.3f}")
