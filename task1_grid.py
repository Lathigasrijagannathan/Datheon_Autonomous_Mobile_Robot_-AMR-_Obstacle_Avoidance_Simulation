import heapq

# Warehouse Grid
grid = [
    [0, 0, 0, 0, 0],
    [0, 1, 1, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0]
]

print("Warehouse Grid:")
for row in grid:
    print(row)

# Count obstacles
obstacle_count = 0

for row in grid:
    for cell in row:
        if cell == 1:
            obstacle_count += 1

print("Total obstacles:", obstacle_count)

# Start and Goal
start = (0, 0)
goal = (4, 4)

print("Start Position:", start)
print("Goal Position:", goal)


# Heuristic Function
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


# Reconstruct Path
def reconstruct_path(came_from, start, goal):
    path = []
    current = goal

    while current != start:
        path.append(current)
        current = came_from[current]

    path.append(start)
    path.reverse()

    return path


# A* Algorithm
def astar(grid, start, goal):
    rows = len(grid)
    cols = len(grid[0])

    open_list = []

    heapq.heappush(
        open_list,
        (heuristic(start, goal), start)
    )

    came_from = {}
    g_score = {start: 0}

    while open_list:

        current = heapq.heappop(open_list)[1]

        if current == goal:
            return reconstruct_path(came_from, start, goal)

        directions = [
            (0, 1),
            (0, -1),
            (1, 0),
            (-1, 0)
        ]

        for dr, dc in directions:

            neighbor = (
                current[0] + dr,
                current[1] + dc
            )

            r, c = neighbor

            if r < 0 or r >= rows or c < 0 or c >= cols:
                continue

            if grid[r][c] == 1:
                continue

            tentative_g = g_score[current] + 1

            if neighbor not in g_score or tentative_g < g_score[neighbor]:

                came_from[neighbor] = current
                g_score[neighbor] = tentative_g

                h = heuristic(neighbor, goal)
                f = tentative_g + h

                heapq.heappush(open_list, (f, neighbor))

    return None


# Find Robot Path
path = astar(grid, start, goal)

print("Robot Path:", path)

if path:
    print("Path Length:", len(path) - 1)
else:
    print("No Path Found")