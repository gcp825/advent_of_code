def parse_buttons(f):

    funcs = {'+': lambda x,y: x + y[0] if x != '0' else y[0],
             '*': lambda x,y: str(int(x) * int(y[0])),
             '/': lambda x,y: str(int(x) // int(y[0])),
             '-': lambda x,y: x.replace(y[0], y[1]),
             'b': lambda x,y: x[:-1] if len(x) > 1 else '0',
             'o': lambda x,y: oct(int(x))[2:]}

    return [(funcs[b.strip('0123456789[]')[:1] or '+'], [x for x in b if x.isdigit()]) for b in open(f).read().split()]


def bfs(buttons, limit, initial_state=(str(0),0)):

    queue, seen = [initial_state], {initial_state}

    while queue:

        display, presses = queue.pop(0)
        results = [(d, min(presses + 1,limit)) for d in {op(display, vals) for op, vals in buttons} if len(d) <= 4]

        queue += [r for r in results if (not limit or r[1] < limit) and r not in seen]
        seen.update(results)

    return sum({int(d) for d,_ in seen})


def main(filepath):

    return tuple(bfs(parse_buttons(filepath), limit) for limit in (3, 0))


print(main('05.txt'))