# McCabe's Cyclomatic Complexity Calculator
# Formula: V(G) = d + 1  (where d = number of decision nodes)

def calculate_cyclomatic_complexity(code):
    # Common decision-making keywords in Python or pseudocode
    decision_keywords = ['if', 'elif', 'for', 'while', 'case', 'catch', 'except']
    
    decisions = 0  # Counter for decision nodes

    # Go through each line of the code
    for line in code.splitlines():
        line = line.strip()
        for keyword in decision_keywords:
            if line.startswith(keyword + " ") or line.startswith(keyword + "("):
                decisions += 1

    # Calculate complexity using formula
    cyclomatic_complexity = decisions + 1
    return cyclomatic_complexity


# Step 1: Read code from MCC.txt
with open("MCC.txt", "r") as file:
    code_content = file.read()

# Step 2: Calculate complexity
complexity = calculate_cyclomatic_complexity(code_content)

# Step 3: Display results
print("Code from MCC.txt:\n")
print(code_content)
print("\nMcCabe’s Cyclomatic Complexity (V(G)) =", complexity)
