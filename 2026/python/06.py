from itertools import groupby

def parse_input(filepath):
    ''' Reformat input to a dict that for each light (the key) holds a set of all adjacent/linked lights'''

    numbers = [list(map(int,line.translate({44:' ', 45:' '}).split())) for line in open(filepath).read().split('\n')]
    connected = {pair for a,*attached in numbers for b in attached for pair in ((a,b),(b,a))}

    return {key: {v for _,v in grp} for key, grp in groupby(sorted(list(connected)), key=lambda x: x[0])}


def get_arbitrary_corner(lights): return [k for k,v in lights.items() if len(v) == 2][0]

def rotate(coords, n=1): return coords if n % 4 == 0 else rotate({k: (-x,y) for k,(y,x) in coords.items()}, (n % 4)-1)

def flip(coords, enabled=True): return {k: (-x,-y) for k,(y,x) in coords.items()} if enabled else coords


def offset(coords, anchors):

    y_offset, x_offset = tuple(anchors[min(anchors.keys())][n] - coords[min(anchors.keys())][n] for n in (0,1))

    return {k: (y + y_offset, x + x_offset) for k,(y,x) in coords.items()}


def flood(lights):
    ''' Part 1: Start with a frontier of all edge lights + flood-fill adjacent lights until only one remains'''

    frontier = {k for k,v in lights.items() if len(v) < 4}
    remainder = set(lights.keys()) - frontier

    while len(remainder) > 1:

        frontier |= {x for x in remainder if lights[x] & frontier}
        remainder -= frontier

    return remainder.pop()


def untangle(lights, anchors={1:(47,30), 2:(29,59), 3:(56,35)}):
    '''
    Part 2: Select a corner light, assume it is top left, and work down through the lights, assigning coords to the left edge.
    Then work across from the left edge, assigning coords to each subsequent column until all lights have coords allocated.
    Flip + rotate those sets of coordinates to create 8 different states/orientations and fix light 1 to the desired location in each.
    Check which of the 8 states has all 3 anchor lights in the correct place, then return the location of light 2026 from that state.
    '''
    edge_length = int(len(lights) ** 0.5)
    coords = {get_arbitrary_corner(lights): (0,0)}

    edge_lights = {k: [v for v in vals if len(lights[v]) < 4] for k,vals in lights.items() if len(vals) < 4}
    for row in range(1, edge_length):
        coords[[v for v in edge_lights[list(coords.keys())[-1]] if v not in coords.keys()][0]] = (row,0)

    for col in range(1, edge_length):
        for light,row in [(l,y) for l,(y,x) in coords.items() if x == col-1]:
            coords[[v for v in lights[light] if v not in coords.keys()][0]] = (row,col)

    orientations = [offset(rotate(flip(coords,enabled),rotations),anchors) for enabled in (0,1) for rotations in range(3)]

    return [d for d in orientations if sorted(d[k] for k in anchors.keys()) == sorted(anchors.values())][0][2026]


def main(filepath):

    return tuple(func(parse_input(filepath)) for func in (flood, untangle))


print(main('06.txt'))