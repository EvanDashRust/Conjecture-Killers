# Rejoining repeated chorded sites

**Written circuit lemma.** Use the R and L pieces, socket names and normal pairings in [the arbitrary overlap argument](overlapping_chords.md#pieces). Work in a dyadic-free graph. At an L count slack +1 for a central turn, minus one for a side turn, using the smaller menu in the table. At R use the four usual slacks
\[
                         r:0,\quad a:2,\quad s:-3,\quad w:-1 .
\]
Change the score of an a turn to **zero** if the two seams it uses go to the same neighboring site. This exception never affects a preassigned normal pairing, which avoided such pairs. Call the resulting number the score of a turn.

Consider any nonempty closed trail of distinct seams, taking different sockets upon arrival and departure. Each L occurs at most once. An R can occur twice, in which case both its turns must be normal, using disjoint socket pairs. There is no constraint on arbitrary single visits.

**Claim.** Sum the scores at the sites visited **exactly once**, giving zero to every repeated site. This sum is at most \(-3\).

No simultaneous choice of independent paths through a reused piece is assumed. The proof splits at repeated sites first. It then uses the possibility of joining several simple circuits by an actual disjoint double traversal of the common site.

## Simple circuits

If every site is visited once, its turn menus can be used independently. Let L,U denote the sum of the minima and the sum of the maxima here and in the price calculation below. A filled interval must have \(U\le2L-3\). In fact a power at or above \(L\ge4\) is at most \(2L-2\). In a miss with a filled interval, necessarily \(L>8\), since the circuit has at least two sites and \(U\ge10\).

The interval is full whenever at least one turn is at an L piece, has type r or w, or at least two turns have type s. The interval contributions together have width at least two and all remaining menu gaps are at most three. The remaining cases are positive a turns, possibly with a single s. As in [Vivian 273](https://github.com/EvanDashRust/Conjecture-Killers/blob/9a0404e0232d19790636baa14fefb88dae3061e1/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-273.md), the only possible miss is a two-site circuit with a and s. To check the small cases directly, two a turns give 4. With at least three they fill from \(2a+6\) through \(6a\), writing a also for the count. This hits 16 at three and four and the doubling bound suffices thereafter. With a single s the cases of two and three a turns give 16. For \(a\ge4\) the interval \([2a+7,6a+5]\) suffices.

For the exceptional digon the actual minimum and maximum are 6 and 11. Its a turn is on parallel seams, so the **score** sum is minus three. Thus the claim holds for simple circuits.

## Eliminating interlaced visits

Induct on the number of repeated sites. At a repeated R split the cyclic word into the two closed segments between occurrences. Each contains at least two seams. The new pair of turns either is normal, or is s,w. If normal, apply induction to both trails. The score contributions from sites now appearing once in each trail, including the splitting site, are nonnegative. No single visit was changed. Thus the old score is at most the sum of the new scores, and the claim follows.

Suppose every split would give s,w. If the visits to U and V interlace in the cyclic word, change the pairing at U to the other **normal** pairing. This keeps one closed trail. Indeed of the three pairings at the double occurrence exactly one would separate the two segments, and that pairing was s,w. The new single trail traverses one of the old segments in reverse relative to the other. This interchanges arrival and departure at just one occurrence of V. Consequently the pairing that splits at V now pairs one socket in \(\{1,4\}\) with one in \(\{3,5\}\) in each new turn. Equivalently, it is the third pairing at V, since its old through pairing and its former splitting pairing are unchanged as unordered sets of pairs. Thus it is normal. Apply the preceding induction step to this trail. Its total score at singly used sites is unchanged. We did not require an arbitrary new normal pairing to avoid parallel seams.

## Tree of simple circuits

In the remaining case the double occurrences do not interlace. Split at all of them. At each split every other double occurrence lies wholly on one side. Consequently the final simple circuits have a tree as their intersection pattern. Every edge of that tree is one site shared by its two incident circuits, and the two turns there are s and w in some order. There are no other common sites. This description follows also by induction on the splits, replacing a node by two adjacent nodes and distributing each old single contact to its unique side. If there are m circuits there are \(m-1\) shared sites.

For any nonempty connected group of the tree nodes, realize **one simple physical cycle** as follows. At a shared site internal to the group, replace the two disjoint socket pairs s and w by a crossing pairing, using disjoint internal paths. With chord 02 one can connect 1 to 3 via 2 or via 0,2, and connect 4 to 5 by its edge. Reflection gives the other crossing pairing. Counting the two outgoing seams, the costs are 5 and 6. Either crossing pairs the two circuits into one. Successively join along the edges of the tree. At every other site belonging to the group use its original single turn. The unused sites are irrelevant. The disjoint paths at each internal join and distinctness of all other used pieces ensure vertex simplicity. Independence is literal, since every choice at a site uses the prescribed sockets there.

Let \(L_i,U_i\) be the minimum and maximum of circuit i before rejoining. Each join reduces the sum of the minima by two, and that of the maxima by four. Indeed it replaces menus with minima 4,3 and maxima 5,5 by the pair cost \([5,6]\). Thus for a star formed by a center i and a subset S of its neighbors, the new price bounds are
\[
                      L_i+\sum_{j\in S}(L_j-2),\qquad
                      U_i+\sum_{j\in S}(U_j-4).                            \tag{1}
\]
With at least two joins this is a **filled** interval since two \([5,6]\) choices have combined width two. With one join and a nonexceptional center, it also is filled. The center had an interval turn left over after deleting its shared turn, since otherwise it was all a apart from a single s or w, excluded except for the exceptional digon. This extra turn supplies the second unit of width.

## Paying for the splits

For a node i of the tree let
\[
                        d_i=-3-\text{score}(i)\ge0
\]
using the simple circuit score. The exceptional digon has \(d_i=0\) and must be a leaf when \(m>1\), since it has only one s or w turn. Two exceptional nodes cannot be adjacent, since a shared site needs w on one side.

For any nonexceptional node, let P be the last power below its minimum. The interval misses all powers, so for integers \(t,u\ge1\) write
\[
                  L_i=P+t,\qquad U_i=2P-u,\qquad
                  2t+u-3\le d_i,\qquad P\ge8.
\]
Suppose i has k neighbors of charge zero, \(k\ge1\). We show \(d_i\ge k+1\). If not, \(u\le k+1\) and \(2t\le k+2\). Each of the k distinct shared turns at i costs at least three. Hence \(3k\le P+t<2P\), and therefore \(t\le(P+6)/5\le P/2\).

Every zero neighbor other than an exceptional digon has parameters \(Q,1,1\) at some power \(Q\ge8\). Its lower and upper increments in (1) are \(Q-1,2Q-5\). The exceptional neighbor gives increments 4,7.

* If some \(Q>P\), this one neighbor reaches \(2Q\) by (1). Indeed \(L_i<2P\le Q\) and \(U_i\ge10\).
* Call a neighbor small if it is exceptional or \(Q<P\). Its lower increment is at most \(P/2\), and at most two thirds of its upper increment. If the total upper increment of the small neighbors reaches u, choose a minimal initial portion reaching u in any order. With one neighbor the lower increment is at most \(P-t\), so \(2P\) is attained. Otherwise each individual upper increment may be taken below u, since a larger one alone suffices. Then \(u\ge8,\ k\ge7\), and the chosen upper total is at most \(2u-2\le2k\). The lower total is at most \(4k/3\le2k-2\le P-t\), using \(3k\le P+t\) and \(2t\le k+2\). Again \(2P\) is attained.
* Hence the small upper total is below u, so there are at most \(\lfloor k/7\rfloor\) small neighbors. All others have \(Q=P\). If \(k=1\), then \(t=1\), and joining the one equal neighbor hits \(2P\). If \(k\ge2\), join two equal neighbors. The minimum is \(3P+t-2<4P\). The maximum is \(6P-u-10\ge4P\) since \(u\le k+1\), \(3k\le2P-1\) and \(P\ge8\). This gives the required contradiction.

Thus each nonexceptional node adjacent to at least one zero-charge node pays their number plus one. In particular the zero-charge nodes form an independent set. If \(m\ge2\), each has at least one neighbor, and every positive node pays at least one for itself in addition to all its zero-charge neighbors. Therefore \(\sum_i d_i\ge m\). Each split introduced an s,w pair of total score minus four. Undoing this bookkeeping, the original score at singly used sites is
\[
              -3m-\sum_i d_i+4(m-1)\le-4 .
\]
This completes the induction.
