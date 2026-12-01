from collections import Counter

def solve(input:str):
    counts = Counter()

    ids = input.split()
    counts = Counter(ids)
    
    totals = 1
    for k,v in counts.most_common()[:3]:
        totals *= int(k)

    totals2 = 1
    for l,w in counts.most_common()[-3:]:
        totals2 *= int(l)

    return (totals, totals2)
    



test_input="""57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

def test():
    assert solve(test_input) == (186276, 193050)


def run(input: str):
    assert solve(input) == (689672100, 157068288)
