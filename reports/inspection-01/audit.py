"""From Swirl root run python3 -B reports/inspection-01/audit.py"""
from collections import defaultdict
from importlib import import_module
from itertools import combinations, product
import sys
sys.path.insert(0, '.')
from notes.appointment.three import actions, held
from swirl.dido import four_marks
live=import_module('notes.two-hands.live')
def routes(stock,calls=(),path=()):
    if len(calls)==2:
        yield calls, path
        return
    for after,_ in actions(stock,False):
        if len(after)==len(stock):
            active,=[s for s in stock if not held(s)]
            h=live.produce(live.Hand(active,2-len(calls)))
            assert h.slip is None and live.produce(h) is None
            bit,back=live.contact(h)
            assert back.slip in after and live.contact(back) is None
            assert bit == sum(active)%2
            yield from routes(after,calls+(sum(active),),path+(after,))
        else:
            yield from routes(after,calls,path+(after,))
records={}
for i,j in product(range(2),repeat=2):
    stock=(live.P,live.TAGS[i],live.ARRIVALS[j])
    paid=live.prepare(j,live.TAGS[i]).slip
    paths=list(routes(stock))
    strict,=[calls for calls,path in paths if path[1]==(paid,) and path[0][0]==stock[2]]
    records[i,j]=strict
    print(i,j,strict,[(c,len(p[-1])) for c,p in paths])
    if (i,j)==(0,1):
        wrong,=[c for c,p in paths if c==(206,372) and len(p[-1])==1]
        print(next(p for c,p in paths if c==wrong))
def listen(calls):
    memory=(0,0,None)
    for n in calls:
        memory,answer=four_marks(memory,bool(n%2))
    return set(answer)
prefixes=defaultdict(set)
for a,b in product(range(2),repeat=2):
    for choose in combinations(range(4),2):
        left,right=iter(records[0,a]),iter(records[1,b])
        calls=tuple(next(left if k in choose else right) for k in range(4))
        for n in range(1,5):
            prefixes[tuple(x%2 for x in calls[:n])].add((a,b))
assert all(listen(bits)==s for bits,s in prefixes.items())
print('strict nonempty prefixes',len(prefixes))
for row in ((wrong[0],*records[1,0]),(*wrong,*records[1,0])):
    print('changed JE',row,listen(row))
assert ((145,227),) in [p[2] for c,p in routes((live.P,live.TAGS[0],live.ARRIVALS[1])) if c==wrong]
print('late commission',list(routes(((145,227),))))
