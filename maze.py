from collections import deque
maze = [
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 1],
    [1, 0, 0, 0, 0],
    [1, 1, 1, 0, 1],
    [0, 0, 0, 0, 0]
]
start = (0, 0)
goal = (4, 4)

queue = deque([start])
visited = [start]
parent = {start: None}
while queue:
    x, y = queue.popleft()
    if (x, y) == goal:
        print("Goal reached!")
        break
    directions=[
        [0,1],
        [1,0],
        [0,-1],
        [-1,0]
    ]
    for dx, dy in directions: 
        nx=x + dx
        ny=y + dy

        if( 0 <= nx < len(maze) and
        0 <= ny < len(maze[0]) and 
        maze[nx][ny] == 0 and 
        (nx, ny) not in visited):
           
            queue.append((nx, ny))
            visited.append((nx, ny))
            parent[(nx, ny)] = (x, y)
else:
    print("we cannot reach the goal")
    exit()

path = []
current = goal
while current is not None:
    path.append(current)
    current = parent[current]
path.reverse()
print("Path from start to goal:", path) 
cost = len(path) - 1
print("Cost of the path:", cost)


    