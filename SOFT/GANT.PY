import matplotlib.pyplot as plt

# Define processes and their properties
processes = ['P0', 'P1', 'P2', 'P3', 'P4']
processing_time = [10, 25, 20, 25, 30]
dependencies = [
    [],         # P0 has no dependencies
    ['P0'],     # P1 depends on P0
    [],         # P2 has no dependencies
    ['P0', 'P2'],  # P3 depends on P0 and P2
    ['P2', 'P3']   # P4 depends on P2 and P3
]

# Initialize start and end times
start_times = [0] * len(processes)
end_times = [0] * len(processes)

# Calculate start and end times for each process
for i in range(len(processes)):
    if not dependencies[i]:
        # If no dependencies → start at time 0
        start_times[i] = 0
    else:
        # If dependencies exist → start after the max end time of dependencies
        max_end = 0
        for dep in dependencies[i]:
            dep_index = processes.index(dep)
            max_end = max(max_end, end_times[dep_index])
        start_times[i] = max_end

    # End time = start time + processing duration
    end_times[i] = start_times[i] + processing_time[i]

# --- Plot Gantt Chart ---
fig, ax = plt.subplots(figsize=(10, 5))

for i, process in enumerate(processes):
    # Draw the task as a horizontal bar
    ax.barh(process, processing_time[i], left=start_times[i], color='skyblue')

    # Add text showing start and end times in the middle of the bar
    ax.text(start_times[i] + processing_time[i] / 2, i,
            f'{start_times[i]}-{end_times[i]}',
            va='center', ha='center', color='black')

# Chart labels and title
ax.set_xlabel('Time (Days)')
ax.set_title('Gantt Chart')

plt.show()
