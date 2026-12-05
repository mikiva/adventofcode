from collections import Counter

def solve(input:str):
    seq="roygbv"
    pos = 0
    for i in input:
        while True:
            pos = (pos + 1)
            if i == seq[pos%len(seq)]:
                break
    return pos

def solve2(input: str):
    seq="oygbvr"
    rev_seq = seq[::-1]
    c = Counter(input)
    new_input_lst = []

    for s in rev_seq:

        n = s * c[s]
        new_input_lst.append(n)

    new_input = "".join(new_input_lst)
    return solve(new_input)    



def test():
    inps=["obbvb", 16, "roygbv",11, "vbgyor",30,  "vvvvvv", 35]
    for i in range(0, len(inps), 2):
        inp = inps[i]
        res = inps[i+1]

        assert solve(inp) == res

    assert solve2("rybryb") == 32
    assert solve2("vrvbvg") == 33
    assert solve2("groovyyoyo") == 55
    assert solve2("roygbvroygbvroygbv") == 103
    


def run(input: str):
    assert solve(input) == 3475
    assert solve2(input) == 5677
