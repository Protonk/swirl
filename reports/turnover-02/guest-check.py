from swirl.freehand import Paper, call
from swirl.glider import opening

expected = {
    False: (((5,3),(3,5),(5,8),(8,5),(8,5),(5,8)), (8,8,13,13,13,13), (13,(13,8))),
    True: (((5,3),(5,3),(5,8),(5,8),(39,29),(39,68)), (8,8,13,13,68,107), (107,(107,68))),
}
words7 = set()
for j in range(1,13):
    for guest in ((13,j),(j,13)):
        for turned in (False,True):
            paper=Paper(((13,None),(13,guest),(13,None),(107,None)), opening(turned).queue)
            callers=[]
            words=[]
            for _ in range(6):
                callers.append(paper.queue[0])
                word,paper=call(paper)
                words.append(word)
            wanted_callers,wanted_words,catch=expected[turned]
            assert tuple(callers)==wanted_callers
            assert tuple(words)==wanted_words
            assert catch in paper.tables
            if turned:
                assert not paper.queue
            else:
                words7.add(call(paper)[0])
assert words7=={13,*range(61,73)}, words7
print('24 loaded guests in each opening; sixth catch preserved; Alike silent; Opposite seventh:',sorted(words7))
