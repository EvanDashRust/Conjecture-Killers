# A distant exit pair with a simultaneous outside return

Use [the two refinements](two_level_gates.md) and [the count](refined_exits.md), including the hypothesis on every smaller two-route constituent used there. Use their constants \(R,A\), and suppose \(G>AL\). There is a genuine central block B at one of the three levels, with exits x,y such that
\[
     d=\operatorname{dist}_B(x,y)\ge G/(2A)
\]
and **an actual interval of simple returns** from x to y outside B, with no further site of B on any return. If this interval is \([\alpha,\beta]\), allowing a singleton, then
\[
                     2\alpha-\beta\le 500(2R+2)d.              \tag{1}
\]
Every simple x,y path inside B can be used with any such return. This is a bound on the signed difference, not on \(\alpha\). The two exits and B may be new after the refinements. In particular the statement is about a single genuine physical geodesic and a compatible exterior.

## Test before discarding a distant block

As in the count, take \(D=\lceil G/A\rceil-1\ge L\) and \(K=(2R+2)D\). At each level first delete the selected residue of block depths and the augmented central nodes with only two real directions. Trim to the subtrees spanned by surviving real contacts. At level two, for this test only, also take such a trim before making any final deletion. An accessible exit is an incident site leading to a real contact in that retained subtree. Consider every active central block on those subtrees. Stop at the **first** level for which two accessible exits in one block have distance above D.

If there were no stopping level, perform just the same proof as [the zero-exception part of the count](refined_exits.md#the-depth-cuts-and-their-cost), with no payments for far blocks. To justify this use, the following are all the required distance checks.

* Every intercontact passage retained for making the low hulls uses only accessible exits at active central blocks. This includes a shortest route in another block along a flank before it is truncated at a first contact. A core contact in an active block is automatically accessible, since it is itself an adjacent surviving real leaf. There can be at most one by the separation bound at that level and the assumed distance test on accessible exits.
* At level two a path between two real contacts in one surviving piece uses only such exits again, so the [three consecutive interval contradiction](two_level_gates.md#why-there-cannot-be-a-third-shallow-passage) still applies. The topology and later cut tests use only existence of paths in omitted branches. They need no length control there.
* The light graph bounds inside a retained tree use only short paths in the new low hulls. A lost incidence is still marked, even if the corresponding unused direction had a distant exit.

Hence the proof with all far-block deletions omitted still gives the contradiction when all **accessible** pairs are short. No conclusion about unexamined pairs in trimmed-off portions has been assumed. In particular there is a stopping level.

## Building the return in that chamber

At the first stopping level choose B attaining the largest distance \(d_*>D\) between accessible exits, over all its retained pieces at this level. Write S for the **current** chamber base, of diameter at most \(200K\). Real contact separation in the region is at least \(G/3\).

If B contains two or more sites of S, they are accessible. Take two minimizing their distance in S. A shortest route there avoids every other site of B. Its singleton price is at most \(200K\), and their distance in B is at least \(G/3\), since a shortest internal path splits into proper passages at successive contacts. This gives both bounds.

Otherwise take exits realizing \(d_*\) if there is no contact in B. If there is just one such contact, use it and an accessible exit at distance at least \(d_*/2\), by the triangle inequality. Thus \(d\ge d_*/2\). Follow the two indicated tree directions out to real contact leaves, using a trivial flank at a contact of S. At each other central block take a shortest path for the indicated pair of exits, of length at most \(d_*\). Stop at the first S hit on each flank, also when this shortens a turn inside another central block. The two tips are distinct by the disjoint outward branches of the original component's contact tree. The flanks miss B except at x,y and miss S except at their tips. This choice permits any shortest S connection of the tips. If S meets B at a single site, that site is one of the tips by construction.

On every nonbare chain traversed by either flank use its true interval of excess at least one. These choices are independent and the truncation at a first contact never splits such a chain. There are at most \(2R+1\) block nodes on the original tree path. Thus the total price of the fixed parts of the flanks, counting ordinary and central turns, is at most \((2R+1)d_*\). The signed difference \(2\alpha-\beta\) is at most
\[
                      (2R+1)d_*+200K\le500(2R+2)d .
\]
Every resulting price joins x,y by a simple route meeting B only at its indicated ends. This proves the claim.

## Consequence for true changes

Apply [the arbitrary-tree bank](geodesic_tree_bank.md) to any shortest x,y path in this B, when the additional smaller-body tests for its clean off-path components are available. They are automatic if **every** smaller ordinary body passes the singleton test. If the exterior trees along the geodesic account for \(\epsilon d\) contacts with multiplicity, a positive fraction of d disjoint unit changes of bounded physical price follows for sufficiently large d, with constants depending only on \(\epsilon,R\). The compatible return needed in that argument is (1). The actual exterior need not have bounded total price. The remaining alternatives include contact concentrated in non-tree or marked regions and a bank too small or placed at the wrong absolute price for closure.

For the same result at the smaller but still very large \(A=10^6(2R+2)\) use [the full-circuit version](refined_price_shortcut.md) of the zero-exception counting proof. No width-band cut is necessary there. The exit selection and the return in this note are unchanged.
