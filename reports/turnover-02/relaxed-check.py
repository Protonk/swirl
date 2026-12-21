from swirl.freehand import Paper, call
from swirl.after_you import move

# For a helper output 21, any unbalanced meeting would have address <= 21.
unbalanced_21 = []
for n in range(3,22):
    for a in range(1,n):
        b=n-a
        if a==b:
            continue
        for j in range(n//2+1,n):
            for guest in ((n,j),(j,n)):
                _, after=call(Paper(((n,guest),),((a,b),)))
                if len(after.queue)==1 and sum(after.queue[0])==21:
                    unbalanced_21.append((n,(a,b),guest))
assert not unbalanced_21

# A two-miss helper with second output calling 21.
two_miss = set()
for x in range(1,21):
    for y in range(1,21):
        if x != y and sum(move(move((x,y))))==21:
            two_miss.add((x,y))
assert two_miss=={(3,5),(5,3)}, two_miss

# Any legal balanced meeting emits adjacent complementary slips;
# its common sum is the old address and new address is greater.
for n in range(3,22):
    for j in range(n//2+1,n):
        _, after=call(Paper(((n,(n,j)),),((j,n-j),)))
        assert after.tables==((n+j,None),)
        x,y=after.queue
        assert y==x[::-1] and sum(x)==sum(y)==n
        assert sum(move(x))==sum(move(y))

# The forced fifth meeting, with actually preparable guests.
words=set()
for j in range(7,13):
    for guest in ((13,j),(j,13)):
        _, after=call(Paper(((13,guest),(13,None)),((8,5),(5,8))))
        _, after=call(after)
        words.add(sum(after.queue[0]))
assert words=={13,*range(67,73)},words
print('Local output checks passed. Forced fifth outputs:',sorted(words))
