"""Finite induction for any length of a string of bridge/block symbols."""

from check_mark_table import F,symbols,mask
alphabet = []
for w,D in symbols:
    future = {q-1-d for q in F for d in D if q>d}
    alphabet.append((1+2*w,int(w==1),mask(D),mask(future)))


def insert(states,blocked,score):
    if any(old>=score and past&blocked==past for past,old in states.items()):
        return False
    losers=[past for past,old in states.items() if score>=old and past&blocked==blocked]
    for past in losers:
        del states[past]
    states[blocked]=score
    return True


def closed():
    table={0:-100}
    for value,first,d,blocked in alphabet:
        assert value-2*first<=4
        insert(table,blocked,value-first)
    while True:
        progress=False
        for u,z in list(table.items()):
            for value,end,d,blocked in alphabet:
                if u&d:continue
                assert z+value-end <= 4
                progress |= insert(table,(u>>1)|blocked,z+value)
        if not progress:
            break
    return table


if __name__=="__main__":
    table=closed()
    print("closed entries",len(table))
    print("forbidden masks in hex and upper scores")
    print(' '.join(f'{u:x}/{z}' for u,z in sorted(table.items())))
    def check(u,z):
        assert any(old>=z and past&u==past for past,old in table.items())
    for value,first,d,blocked in alphabet:
        check(blocked,value-first)
    steps=0
    for u,z in table.items():
        for value,end,d,blocked in alphabet:
            if u&d:continue
            assert z+value-end <= 4
            check((u>>1)|blocked,z+value)
            steps+=1
    print('first symbols',len(alphabet),'allowed transitions',steps)
