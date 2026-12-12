from math import prod
from heapq import heappush, heappop

def parse_input(filepath):

    grids = [[line.strip() for line in grid.split('\n')] for grid in open(filepath).read().split('\n\n')]

    return [{(y,x):g[y][x] for y in range(len(g)) for x in range(len(g[0]))} for g in grids]


def distance_away(positions,distances):

    return max(dist[pos] for pos, dist in zip(positions, distances))


def bfs(grid, origin):

    queue, steps, seen = [(origin)], 0, {origin: 0}

    while queue:
        steps, new_queue = steps + 1, []
        for y,x in queue:
            moves = [(r,c) for r,c in [(y-1,x),(y,x+1),(y+1,x),(y,x-1)] if grid.get((r,c),'X') in '.@' and (r,c) not in seen]
            new_queue += moves
            seen.update({m:steps for m in moves})
        queue = new_queue

    return seen


def a_star(grid, robots):

    adjust = [(1,0),(0,1),(0,-1),(-1,0)]
    origin, target, distances = (tuple(r[n] for r in robots) for n in range(3))
    grid, seen = {k for k,v in grid.items() if v != '#'}, {origin}

    queue = [(distance_away(origin,distances), 0, origin)]

    while queue:
        _, steps, positions = heappop(queue)

        if positions == target: return steps

        for move in [tuple((y+a,x+b) if (y+a,x+b) in grid else (y,x) for y,x in positions) for a,b in adjust]:
            if move not in seen:
                heappush(queue, (steps + distance_away(move,distances) + 1, steps + 1, move))
                seen.add(move)


def main(filepath):

    grids = parse_input(filepath)

    robots = [tuple(k for k,v in grid.items() if v == '@') for grid in grids]
    shelters = [tuple(k for k,v in grid.items() if v == 'S') for grid in grids]
    seen = [tuple(bfs(grid,s) for s in shelters[i]) for i,grid in enumerate(grids)]

    part_one = prod(sum(d[r] for r,d in zip(robots[i],seen[i])) for i in range(len(grids)))
    part_two = prod(a_star(grids[i],list(zip(*z))) for i,z in enumerate(zip(robots, shelters, seen)))

    return part_one, part_two


print(main('10.txt'))