from itertools import product, combinations
arrivals = dict(E=(30,55), J=(51,89))
def held(x):
    assert min(x)>0 and x[0]!=x[1]
    return min(x)%3==0
def join(x,y):
    assert held(x) and held(y)
    return tuple(map(sum,zip(x,y)))
def move(x):
    assert not held(x)
    return tuple(sum(x) if i==min(x) else i for i in x)
def run(fixed,a):
    prep=join((34,21),fixed)
    live=join(prep,arrivals[a])
    first=move(live)
    second=move(first)
    return prep, live, first, second
hands=[{a:run(f,a) for a in arrivals} for f in [(60,6),(12,6)]]
for h in hands:
    for a,path in h.items():
        print(a,path,[sum(x)%2 for x in path],held(path[-1]))
for start in range(3):
    print('start',start)
    for pair in product('EJ',repeat=2):
        tapes=[''.join(str(sum(x)%2) for x in h[a][start:start+2]) for h,a in zip(hands,pair)]
        possible=set()
        for left in combinations(range(4),2):
            t=list(map(iter,tapes))
            row=''.join(next(t[int(i not in left)]) for i in range(4))
            possible.update(row[:j] for j in range(5))
        print(''.join(pair),tapes,sorted(x for x in possible if x.count('0')==3))
