from collections import Counter





def check_if_belongs_to_square(x,y, rows):

    count = 0
    
    sx, sy = x, y
    while True:

        x += 1
        y += 1

        if x >= len(rows[0]) and y >= len(rows):
            break


        if x >= len(rows[0]) or y >= len(rows):
            continue
        tl = rows[sy][sx]
        tr = rows[sy][x]
        bl = rows[y][sx]
        br = rows[y][x]


        if all([tl == "#", tr == "#", bl == "#", br == "#"]):
            count += 1
            continue

        #rotate(sx,sy,x,y)


    return count



def solve(input:str):
    rows = input.split()
    squares = 0
    trees =[]
    for idy, row in enumerate(rows):
        for idx, point in enumerate(row):
            if point == "#":
                trees.append([idx, idy])
                x,y = idx, idy

                squares += check_if_belongs_to_square(x,y, rows)
                    

    
    return squares
   


def test():
    assert solve(sq1) == 1
    #assert solve(sqr1) == 1, f'is {solve(sqr1)}'
    #assert solve(sqr196) == 196, f'is {solve(sqr196)}'
    assert solve(sq2) == 2
    assert solve(sq5) == 5

def run(input: str):
    assert solve(input) == 275


sq1 = """#...#
.....
.....
.....
#...#"""

sqr1=""".#...
....#
.....
#....
...#."""



sq2 = """#..#
.##.
.##.
#..#
"""


sq5 = """#.#.#
.....
#.#.#
.....
#.#.#
"""

sqr196="""#######
#######
#######
#######
#######
#######
#######
"""