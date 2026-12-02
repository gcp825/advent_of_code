#  Tried to think of some clever mathy way of doing this, but in the end just went with a nested list
#  of precalculated point-to-point distances

def calculate_distances(waypoints):

    distances = {}
    for i in range(len(waypoints)):
        distances[waypoints[0]] = {v:((i-1) % len(waypoints)) + 1 for i,v in enumerate(waypoints)}
        waypoints = waypoints[1:] + waypoints[:1]

    return distances


def prioritise_moves(moves, distances):

    new_moves, remaining_moves = [] + moves[:1], [] + moves[1:]

    while remaining_moves:
        new_moves += [choose_next_move(new_moves[-1], remaining_moves, distances)]
        remaining_moves.remove(new_moves[-1])

    return new_moves


def choose_next_move(location, moves, distances):

    return sorted((distances[location][m], m) for m in set(moves))[-1][1]


def main(filepath):

    distances = calculate_distances('roygbv')
    moves = list('r' + open(filepath).read().strip('\n'))
    prioritised_moves = prioritise_moves(moves, distances)

    return tuple(sum(distances[a][b] for a,b in zip(m, m[1:])) for m in (moves, prioritised_moves))


print(main('02.txt'))