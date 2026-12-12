def parse_input(filepath):

    input = [x[2:3]+x[4:5]+x[7:] for x in [y.split() for y in open(filepath).read().split('\n')]]

    return [(*[int(x) if x[0] not in '<a>' else x for x in y], *[None]*2)[:4] for y in input]


def adjust(acc, a, b, direction='<'):

    return a - acc if type(a) == int else acc + (b * (1 if direction == '>' else -1))


def split_ranges(ranges, condition, val):

    return [r for lo,hi in ranges
              for bisect in (val-(1 if condition == '<' else 0),)
              for r in ([(lo,bisect),(bisect+1,hi)] if lo <= bisect <= hi and lo < hi and bisect+1 <= hi else [(lo,hi)])]


def merge_ranges(ranges):

    queue, output, a, b = (q := list(sorted(ranges)), [], *q.pop(0))

    while queue:

        c,d = queue.pop(0)
        overlap = True if a <= c <= b+1 else False

        if overlap:
            b = max(b,d)
        else:
            output += [(a,b)]
            a,b = (c,d)

    return output + [(a,b)]


def run_forwards(instructions, acc):

    for a, b, condition, c in instructions:
        if not condition or (condition == '>' and acc > c) or (condition == '<' and acc < c):
            acc = adjust(acc,a,b,'>')

    return acc


def run_backwards(instructions, acc):

    ranges = [(acc,acc)]

    for a, b, condition, c in instructions[::-1]:

        if not condition:
            # Just apply the instruction across all ranges
            ranges = [tuple(sorted((adjust(lo,a,b), adjust(hi,a,b)))) for lo,hi in ranges]

        else:
            # Bisect any range that spans the comparator value for ease of discard or retention
            ranges = split_ranges(ranges, condition, c)

            # Retain the ranges (as-is) that would have been discarded by the instruction
            discards = [(lo,hi) for lo,hi in ranges if (condition == '<' and lo >= c) or (condition == '>' and hi <= c)]

            # Apply the instruction to all ranges
            ranges = [tuple(sorted((adjust(lo,a,b), adjust(hi,a,b)))) for lo,hi in ranges]

            # As the ranges have shifted, we again need to bisect any range that spans the comparator value
            ranges = split_ranges(ranges, condition, c)

            # Retain just the adjusted ranges for which the condition is true
            retained = [(lo,hi) for lo,hi in ranges if (condition == '<' and hi < c) or (condition == '>' and lo > c)]

            # Combine the discarded and retained ranges and merge any overlapping ranges together
            ranges = merge_ranges(discards + retained)

    return sum(len(range(a,b+1)) for a,b in ranges)


def main(filepath):

    return tuple(func(parse_input(filepath), 2026) for func in (run_forwards, run_backwards))


print(main('11.txt'))