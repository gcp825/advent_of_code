from collections import namedtuple

def parse_input(f):

    return {(y,x) for y,row in enumerate(open(f).read().split('\n')) for x,val in enumerate(row) if val == '#'}


def get_pairs(trees):

    Tree = namedtuple('Tree', 'y x')

    return [(Tree(y,x), Tree(yy,xx), yy-y, xx-x) for y,x in trees for yy,xx in trees if yy > y and xx > x]


def main(filepath):

    trees = parse_input(filepath)
    pairs = get_pairs(trees)

    squares = sum(1 for a,b,y,x in pairs if (a.y, b.x) in trees and (b.y, a.x) in trees and y == x)
    rotated = sum(1 for a,b,y,x in pairs if (a.y+x, a.x-y) in trees and (b.y+x, b.x-y) in trees)

    return squares, squares + rotated


print(main('03.txt'))