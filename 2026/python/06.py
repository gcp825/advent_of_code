# Would like to tidy this up, but I've done so much bug-fixing this morning I'm not in the mood right now!

from itertools import groupby

def parse_input(filepath):
    '''
    Reformat input to a dictionary that for each light (the key) holds a set of all adjacent/linked lights
    '''
    raw = [(x,y.split(',')) for line in open(filepath).read().split('\n') for x,y in [tuple(line.split('-'))]]
    conns = {(int(x), int(z)) for x,y in raw for z in y} | {(int(z), int(x)) for x,y in raw for z in y}

    return {key : {v for _,v in grp} for key, grp in groupby(sorted(list(conns)), key=lambda x: x[0])}


def get_arbitrary_corner(lights): return [k for k,v in lights.items() if len(v) == 2][0]

def rotate(coords): return {k: (-x,y) for k,(y,x) in coords.items()}

def flip(coords): return {k: (-x,-y) for k,(y,x) in coords.items()}


def apply_offset(coords, target, target_location):

    row_offset, col_offset = tuple(target_location[n] - coords[target][n] for n in (0,1))

    return {k: (y+row_offset, x+col_offset) for k,(y,x) in coords.items()}


def flood(lights):
    '''
    Part 1: Start with a frontier of all edge lights + expand by flood-filling adjacent lights until only one remains
    '''
    frontier = {k for k,v in lights.items() if len(v) < 4}
    remainder = set(lights.keys()) - frontier

    while len(remainder) > 1:

        frontier |= {x for x in remainder if lights[x] & frontier}
        remainder -= frontier

    return remainder.pop()


def untangle(lights):
    '''
    Part 2: Select a corner light, assume it is top left, and work down through the lights, assigning coords to the left edge.
    Then work across from the left edge, assigning coords to each subsequent column until all lights have coords allocated.
    Flip and rotate those sets of coordinates to create 8 different orientations and then fix light 1 to the desired location.
    Check which of the 8 orientations have lights 2 and 3 in the correct place, and then return the location of light 2026.
    '''
    orientations, target_alignment = [], [(47,30),(29,59),(56,35)]
    coords = {get_arbitrary_corner(lights): (0,0)}

    edge_lights = {k: [v for v in vals if len(lights[v]) < 4] for k,vals in lights.items() if len(vals) <= 3}
    for row in range(1, int(len(lights) ** 0.5)):
        coords[[v for v in edge_lights[list(coords.keys())[-1]] if v not in coords.keys()][0]] = (row,0)

    for col in range(1, int(len(lights) ** 0.5)):
        for light,row in [(l,y) for l,(y,x) in coords.items() if x == col-1]:
            coords[[v for v in lights[light] if v not in coords.keys()][0]] = (row,col)

    for _ in range(2):
        for _ in range(4):
            coords = rotate(coords)
            orientations += [apply_offset(coords,1,target_alignment[0])]
        coords = flip(coords)

    return [d for d in orientations if [d[2],d[3]] == target_alignment[-2:]][0][2026]


def main(filepath):

    return tuple(func(parse_input(filepath)) for func in (flood, untangle))


print(main('06.txt'))