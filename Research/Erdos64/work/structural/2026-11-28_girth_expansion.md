# A girth-sensitive circumference obstruction for triangle expansions

Write g for the girth and h for the circumference of a cubic quotient with no good cycle, with a good length s meaning that [2s,3s] contains a power of two. Let P be the largest power strictly below h and let C be a shortest cycle longer than P, of length L. Then L>P>3h/4. As in the all-ears strengthening, at least L/2 vertices U of C begin no off-cycle ear shorter than their cyclic separation from its other endpoint.

Delete C's cycle edges to form J. Let t=⌊(g−1)/2⌋. For i∈U the rooted ball in J has no other terminal at distance at most t, since the J-path and a short C-arc would give a cycle of length at most 2t<g. The ball reaches 1,2,4,…,2^(t−1) exterior vertices at respective distances 1,…,t: any collision among paths gives a cycle of length at most 2t and any horizontal edge before the final layer gives one shorter still. The root has only its one off-cycle edge and every other nonterminal vertex is cubic. Thus each i has 2^t−1 exterior vertices in its ball. If two inactive roots see the same x in their balls then a J-path joining them has length at most 2t and internal vertices off C (terminals are leaves). Their cyclic separation is therefore at most 2t. Fixing any one such root shows there are at most 4t+1 of them for every x. Consequently

    n ≥ L + (2^t−1)L / (2(4t+1)).

Liu, Yu and Zhang proved h=Ω(n^(4/5)) for 3-connected cubic graphs. For any fixed ε>0, a 3-connected cubic quotient with g≥(2/5+ε)log₂n has a good cycle for all sufficiently large orders. Indeed the preceding inequality implies 2^t=O(t n^(1/5)). The usual binary tree argument for a cubic graph of girth g gives t=O(log n), whereas the girth hypothesis yields 2^t=Ω(n^(1/5+ε/2)). This contradiction proves the assertion. It applies to the original graph after triangle expansion of every quotient vertex.

Circumference result: https://doi.org/10.1016/j.jctb.2017.08.008.
