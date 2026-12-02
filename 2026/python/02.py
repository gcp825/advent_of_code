#  Tried to think of some clever mathy way of doing this, but in the end just went with a nested list
#  of precalculated point-to-point distances

def calculate_distances(waypoints):

    distances = {}
    for i in range(len(waypoints)):
        distances[waypoints[0]] = {v:((i-1) % len(waypoints)) + 1 for i,v in enumerate(waypoints)}
        waypoints = waypoints[1:] + waypoints[:1]

    return distances


def main(filepath):

    distances = calculate_distances('roygbv')
    moves = list('r' + open(filepath).read().strip('\n'))
    sorted_moves = list(sorted(moves, key=lambda m: distances['r'][m], reverse=True))

    return tuple(sum(distances[a][b] for a,b in zip(m, m[1:])) for m in (moves, sorted_moves))


print(main('02.txt'))