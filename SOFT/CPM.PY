from collections import defaultdict

def read_file(filename):
    """Reads input data from a text file and splits each line into parts."""
    with open(filename, "r") as file:
        return [line.strip().split() for line in file]

def calculate_te(row):
    """Calculates the expected time (te) using the PERT formula."""
    to, tm, tp = map(int, row[1:4])
    return (to + 4 * tm + tp) / 6

def create_graph_and_cost_dict(data):
    """
    Creates two dictionaries:
    - graph: adjacency list of all connected nodes
    - cost_dict: dictionary of path and its expected time (te)
    """
    graph = defaultdict(list)
    cost_dict = {}

    for row in data:
        start, end = map(int, row[0].strip("()").split(","))
        te = calculate_te(row)
        graph[start].append(end)
        cost_dict[(start, end)] = te

    return graph, cost_dict

def find_all_paths_with_cost(graph, cost_dict, start, end, path=None, cost=0):
    """
    Recursively finds all possible paths from start to end along with their total cost.
    Returns a list of tuples in the format: [([path_nodes], total_cost), ...]
    """
    path = path or [start]

    if start == end:
        return [(path, cost)]

    if start not in graph:
        return []

    paths = []
    for node in graph[start]:
        if node not in path:
            new_cost = cost + cost_dict[(start, node)]
            new_paths = find_all_paths_with_cost(
                graph, cost_dict, node, end, path + [node], new_cost
            )
            paths.extend(new_paths)

    return paths

def main(filename):
    data = read_file(filename)

    # Extract the source (first node) and finish (last node)
    source = int(data[0][0].strip("()").split(",")[0])
    finish = int(data[-1][0].strip("()").split(",")[1])

    print(f"\nSource: {source}")
    print(f"Finish: {finish}\n")

    graph, cost_dict = create_graph_and_cost_dict(data)

    # Display the input table with calculated te values
    print("Original Paths:")
    print("\nPaths\t to\t tm\t tp\t te")
    for row in data:
        path = row[0]
        to, tm, tp = map(int, row[1:4])
        te = calculate_te(row)
        print(f"{path}\t {to}\t {tm}\t {tp}\t {te:.2f}")

    # Find all possible paths and their total cost
    all_paths_with_costs = find_all_paths_with_cost(graph, cost_dict, source, finish)

    print(f"\nAll possible paths from {source} to {finish} with their costs are:")
    for path, cost in all_paths_with_costs:
        print(f"Path: {path}, Cost: {cost:.2f}")

    # Determine the critical path (the one with maximum cost)
    critical_path = max(all_paths_with_costs, key=lambda x: x[1])
    print(f"\nCritical Path: {critical_path[0]} with te: {critical_path[1]:.2f}")

if __name__ == "__main__":
    filename = "cpm.txt"
    main(filename)
