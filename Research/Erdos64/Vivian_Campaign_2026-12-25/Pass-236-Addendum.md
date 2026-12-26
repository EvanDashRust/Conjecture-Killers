# Pass 236 addendum — Three-hub pseudoforest target has no trees or isolates

**Status: OPEN.** Use the three-hub pseudoforest case of [Pass 236](Pass-236.md), with eta=0 and no terminal-free pure cycle. Keep Pass 234's quantities m,q,e,b,I,c_C,c_tree. The physical mixed projection bound gives

    |J| <= 3+6m+3q+5e+3b-5I-8c_tree+2c_C
         <= 31-5I-8c_tree,

since c_C<=b, e+b<=2 and 6m+3q<=18.

As |J|>=24, there is no nontrivial tree component (c_tree=0), and I<=1. If I=1 and the isolate is an original terminal then e+b<=1, giving |J|<=21. If I=1 and the isolate is nonterminal, it has all three distinct Y neighbors. Its single site supplies length-two options on every pair of hubs. Any other length-two opening has disjoint interior and closes a square with the corresponding option. Hence m=1 and the score 6m+3q<=15 (q<=3), giving |J|<=3+15+10-5=23. Both cases contradict the lower bound. Thus **every exterior component is unicyclic**, with no isolates. At least one original terminal belongs to F (otherwise e+b=0 and |J|<=21); in fact both belong there if |J|>=27, as one terminal gives e+b<=1 and |J|<=26. Also m>=1 since m=0 gives |J|<=22. If m=1, the order ceiling is 28; m=2 forces q<=2; m=3 forces q=0.

## Pure cycles bearing terminals

There can be at most two pure cycles, each bearing at least one original terminal. The original terminals are nonadjacent; on a pure-cycle component each original terminal has degree two in F and no hub contact. All other vertices have a Y label. Retaining one chosen contact at each such vertex and cutting at terminals divides the rim into one or two nonempty marked words. Each word lies in the complete three-hub path-word catalogue of Pass 234. The exhaustive labeled list has 258 words of lengths one through eight (obtained by prefix extension with actual C4/C8/16 rejection). For a one-terminal rim, test each word between the two accesses at the unmarked terminal. For a two-terminal rim, test the 258 squared concatenations with one unmarked terminal between the words at each join; the two terminals are nonadjacent by construction. For every candidate test actual C4/C8/C16 of the rim plus contacts. The exact results are:

| terminals on rim | admissible candidate labelings before tests | surviving labeled words | max rim length |
|---:|---:|---:|---:|
| 1 | 255 | 42 | 6 |
| 2 | 66,564 | 108 | 7 |

In the first case every length-six survivor supplies a length-four opening for each of the three hub pairs. In the second case every length-seven survivor supplies such openings for exactly two hub pairs. The complete counts by pair-option bitmask and length are in the receipt. A specific choice of contacts, one per marked site, suffices: these are necessary conditions even if further contacts exist.

Every pure cycle bearing terminals supplies at least one length-four opening (the literal two-edge rim path between the corresponding marked sites). In particular if m=3 there can be **no pure cycle**: all three different length-two projected pairs are present, and the complementary two plus a pure-cycle length-four option make a physical 8-cycle. If m=2, the pure-cycle option masks cannot include the missing complementary pair, so a one-terminal rim of length six is impossible. Furthermore option sets of different pure-cycle components must be disjoint, because equal length-four pairs from two private components close an 8-cycle. These are one-option-at-a-time exclusion arguments, not claims of joint disjointness within a single rim.

Thus the remaining order-24–31 three-hub pseudoforest target is a disjoint union of nontrivial unicyclic components; pure cycle components are severely bounded and are absent altogether when m=3. This is a reduction for a real finite search, not an exhaustive exclusion of that target, nor a claim that a three-hub pseudoforest must exist. No Lean certification.
