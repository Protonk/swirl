from itertools import product

def check(x,y):
    assert 0<min(x,y)<max(x,y)
    return min(x,y)%3==0

def marks(k,a):
    u,v={'E':(30,55),'J':(51,89)}[a]
    assert check(34,21) and check(k,6) and check(u,v)
    x,y=34+k,21+6
    assert check(x,y)
    x+=u
    y+=v
    path=[(x,y)]
    out=''
    for i in range(2):
        assert not check(x,y)
        written=x+y
        if x<y:
            x=written
        else:
            y=written
        out+=str(written%2)
        path.append((x,y))
    print(k,a,path,out,check(x,y))
    return out

records={(k,a):marks(k,a) for k in (60,12) for a in 'EJ'}
for a,b in product('EJ',repeat=2):
    for schedule in product('LR',repeat=3):
        if len(set(schedule))==1:
            continue
        supply={'L':iter(records[60,a]),'R':iter(records[12,b])}
        word=''.join(next(supply[h]) for h in schedule)
        print(a+b,''.join(schedule),word)
        assert (word=='000')==(a+b=='EE')
