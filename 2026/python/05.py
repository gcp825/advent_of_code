def parse_buttons(filepath):

    funcs = {'+': lambda x,y: x.lstrip('0') + y[0],
             '*': lambda x,y: str(int(x) * int(y[0])),
             '/': lambda x,y: str(int(x) // int(y[0])),
             '-': lambda x,y: x.replace(*y),
             'b': lambda x,y: x[:-1] or '0',
             'o': lambda x,y: oct(int(x))[2:]}

    return [(funcs[b.strip('0123456789[]')[:1] or '+'], [*filter(str.isdigit, b)]) for b in open(filepath).read().split()]


def bfs(buttons, limit):

    queue, seen, presses = {str(0)}, {str(0)}, 0

    while queue and (not limit or presses < limit):

        new_queue = {d for display in queue for op, nums in buttons for d in [op(display, nums)] if len(d) <= 4} - seen
        queue, seen, presses = (new_queue, seen | new_queue, presses + 1)

    return sum(map(int,seen))


def main(filepath):

    return tuple(bfs(parse_buttons(filepath), limit) for limit in (3,0))


print(main('05.txt'))