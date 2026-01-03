# Function Point Analysis Program

ar = [[0 for _ in range(4)] for _ in range(6)]
categories = ["Input", "File", "Query", "Interface", "Output"]

# --- Step 1: Initial Values ---
for i, category in enumerate(categories):
    ar[i][0] = int(input(f"Enter Initial Value of '{category}': "))

# --- Step 2: Weighting Factors ---
w1 = float(input(f"Enter Weighing Factor of Simple (default 0.5): ") or 0.5)
w2 = float(input(f"Enter Weighing Factor of Average (default 1.0): ") or 1.0)
w3 = float(input(f"Enter Weighing Factor of Complex (default 1.5): ") or 1.5)

# --- Step 3: Ratios for each category ---
for i, category in enumerate(categories):
    inputt = input(f"Enter Input Ratio of '{category}': ")
    if ":" in inputt:
        temp = list(map(int, inputt.split(":")))
        total = sum(temp)
        for j in range(3):
            ar[i][j + 1] = temp[j] * ar[i][0] // total
    else:
        j = ["simple", "average", "complex"].index(inputt.lower())
        ar[i][j + 1] = ar[i][0]

# --- Step 4: Features of the Product (user enters percentage-like values) ---
print("Enter Features of the Product (Enter 00 to Stop):")
features = []
while True:
    val = input()
    if val == "00":
        break
    try:
        val = val.replace("%", "")
        features.append(float(val))
    except ValueError:
        print("Invalid input, please enter a number or 00 to stop.")

# --- Step 5: Calculations ---
# Total for each complexity column
ar[5][1:] = [sum(ar[i][j] for i in range(5)) for j in range(1, 4)]

# Compute UFP
ufp = (ar[5][1] * w1) + (ar[5][2] * w2) + (ar[5][3] * w3)

# Compute TDI (using feature averages)
tdi = sum(features) / 100 if features else 0
vaf = (tdi * 0.01) + 0.65
afp = ufp * vaf

# --- Step 6: Display Table and Results ---
print("\nFull Table:")
print("Category\tInitial Value\tSimple\tAverage\tComplex")

temp = ["Input", "File", "Query", "Interface", "Output", "Total"]
for i in range(6):
    print(f"{temp[i]:<10}\t{ar[i][0]:<14}\t{ar[i][1]:<6}\t{ar[i][2]:<7}\t{ar[i][3]:<7}")

print(f"\nUn-adjusted Function Point: {ufp:.1f}")
print(f"Total Degree of Influence: {tdi:.1f}")
print(f"Value Added Factor: {vaf:.3f}")
print(f"Adjusted Function Point: {afp:.3f}")
