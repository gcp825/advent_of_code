#  Both solutions depend on identifying all pairs of trees where the 2nd tree is south east of the 1st tree.
#
#  In Part 1 we consider only pairs where the trees could represent opposite corners of a square (distance between
#  the trees on both the y and x axes are equal). We can then check whether there are trees at the other two coordinate
#  locations that would form a square.
#
#  In Part 2 the pairs represent the top right edge of the diamond (rotated square), and based upon the distance
#  between the two trees on the y and x axes, we can calculate where the corresponding trees that would form the
#  bottom left edge would be, then check those coordinates for trees. We can add the number of diamonds found this
#  way to the number of squares found in Part 1 to give the answer.

from collections import namedtuple

def parse_input(f):

    return {(y,x) for y,row in enumerate(open(f).read().split('\n')) for x,val in enumerate(row) if val == '#'}


def get_pairs(trees):

    Tree = namedtuple('Tree', 'y x')

    return [(Tree(y,x), Tree(yy,xx), yy-y, xx-x) for y,x in trees for yy,xx in trees if yy > y and xx > x]


def main(filepath):

    trees = parse_input(filepath)
    pairs = get_pairs(trees)

    squares = sum(1 for a,b,y,x in pairs if y == x and (a.y, b.x) in trees and (b.y, a.x) in trees)
    rotated = sum(1 for a,b,y,x in pairs if (a.y+x, a.x-y) in trees and (b.y+x, b.x-y) in trees)

    return squares, squares + rotated


print(main('03.txt'))