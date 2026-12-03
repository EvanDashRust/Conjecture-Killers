"""Independent local proof of the three elementary odd-group alternatives."""
from collections import Counter
from itertools import combinations_with_replacement
from verify_odd_winding import spectra,allowed
def check():
    types=spectra();hist=Counter()
    for (S,A),(T,B) in combinations_with_replacement(types,2):
        for r in range(4):
            for s in range(r+1):
                w=allowed(A,B,r,s)
                if (1,1)in w:hist['single']+=1
                elif {(1,2),(2,2)}<=w:hist['one_two_or_two_two']+=1
                else:
                    assert {(1,2),(3,3)}<=w and {5,6}<=S and 5+5+6==16
                    hist['one_two_or_three_three']+=1
    assert sorted(hist.values())==[1,56,493]
    print(dict(hist))
if __name__=='__main__':check()
