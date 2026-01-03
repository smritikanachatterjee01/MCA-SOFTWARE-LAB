import math
from collections import Counter

# --- Read file ---
with open("test.txt", "r") as file:
    lines = file.readlines()

# --- Tokenize ---
temp = []
for line in lines:
    temp.extend(line.replace(";", " ;").replace(",", " ,").split())

# --- Count tokens ---
d = Counter(temp)

# --- Define operator keywords ---
operators_list = [
    "=", "+", "-", "*", "/", "%", "<", ">", "<=", ">=", "==", "!=",
    "(", ")", "{", "}", "[", "]", ";", ",", "and", "or", "if", "print", "read"
]

# --- Count operators & operands ---
n1 = n2 = N1 = N2 = 0

for token, count in d.items():
    if token in operators_list:
        n1 += 1
        N1 += count
    else:
        n2 += 1
        N2 += count

# --- Compute main metrics ---
n = n1 + n2
N = N1 + N2

# Avoid log(0)
def safe_log2(x):
    return math.log2(x) if x > 0 else 0

# --- Halstead metrics ---
# Estimated Length
N_hat = (n1 * safe_log2(n1)) + (n2 * safe_log2(n2))
# Volume
V = N * safe_log2(n)
# Difficulty
D = (n1 / 2) * (N2 / n2) if n2 > 0 else 0
# Effort
E = D * V
# Time (seconds)
T = E / 18
# Bugs (delivered)
B = (E ** (2/3)) / 3000 if E > 0 else 0

# --- Display ---
print(f"Distinct Operators (n1): {n1}")
print(f"Distinct Operands (n2): {n2}")
print(f"Total Operators (N1): {N1}")
print(f"Total Operands (N2): {N2}")
print(f"Program Vocabulary (n): {n}")
print(f"Program Length (N): {N}")
print(f"Estimated Length (N̂): {N_hat:.2f}")
print(f"Volume (V): {V:.2f}")
print(f"Difficulty (D): {D:.2f}")
print(f"Effort (E): {E:.2f}")
print(f"Time (T): {T:.2f} sec")
print(f"Estimated Bugs (B): {B:.5f}")

