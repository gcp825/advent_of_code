from bisect import bisect

def parse_input(f):

    return tuple(int(x) if x.isnumeric() else x for x in [line.split(': ')[1] for line in open(f).read().split('\n')])


def chunk_positions(seed, start, length):

    positions = [0, len(seed)]

    while positions[-1] < start + length:
        positions += [positions[-1] + len(positions) -1]

    return positions


def trace_back_to_seed(position, chunk_start_positions):

    while position >= chunk_start_positions[1]:

        step = bisect(chunk_start_positions, position) - 1
        chunk_start = chunk_start_positions[step]
        offset = position - chunk_start
        position = ((2 * step) - 2) - offset

    return position


def get_password(seed, start, length, offset):

    chunk_start_positions = chunk_positions(seed, start+offset, length)
    seed_indices = [trace_back_to_seed(i, chunk_start_positions) for i in range(start-1+offset, start-1+offset+length)]

    return ''.join(seed[i] for i in seed_indices)


def main(filepath):

    return tuple(get_password(*parse_input(filepath),n) for n in (0,10**14))


print(main('08.txt'))