from collections import Counter
from functools import reduce

def parse_input(filepath):

    return [int(x) for x in open(filepath).read().split('\n')]


def multiply_slice(iterable, n):

    return reduce(lambda x,y: x*y, [v for v, _ in Counter(iterable).most_common()][min(0,n):][:abs(n)])


def main(filepath):

    return tuple(multiply_slice(parse_input(filepath),n) for n in (3,-3))


print(main('01.txt'))