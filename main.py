# Tiny Maze: shortest path (fewest steps) from S to E in each maze.
# Input files in $I (default /input) hold a case count, then per case
# "R C" and R grid rows using '#', '.', 'S', 'E'. BFS gives the fewest
# steps; unreachable exits answer -1. Answers go to $O/<name>.out.
import os
from collections import deque

I = os.getenv('I', '/input')
O = os.getenv('O', '/output')

for name in os.listdir(I):
    lines = open(I + '/' + name).read().splitlines()
    i = 1
    out = []
    for _ in range(int(lines[0])):
        R, C = map(int, lines[i].split())
        grid = lines[i + 1:i + 1 + R]
        i += R + 1
        start = [(x, y) for x in range(R) for y in range(C) if grid[x][y] == 'S'][0]
        dist = {start: 0}
        queue = deque([start])
        answer = -1
        while queue:
            x, y = queue.popleft()
            if grid[x][y] == 'E':
                answer = dist[x, y]
                break
            for X, Y in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if 0 <= X < R and 0 <= Y < C and grid[X][Y] != '#' and (X, Y) not in dist:
                    dist[X, Y] = dist[x, y] + 1
                    queue.append((X, Y))
        out.append(str(answer))
    # One answer per case, newline-terminated, mirroring the input name.
    open(O + '/' + name[:-3] + '.out', 'w').write('\n'.join(out) + '\n')
