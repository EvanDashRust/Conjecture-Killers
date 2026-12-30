# Two real bivalents when the other bivalents see one common apex

30 December 2026 UTC. Written consequence of [the movable-end reduction](movable_gcd.md), [peripheral cycle decomposition](movable_step.md) and [the clean strand lemma](clean_strands.md).

## Claim

Let B be a finite simple 2-connected graph without a square or octagon. Partition its bivalents into R and Z, with \(|R|\ge2\). Suppose no two distinct Z sites have a simple path of length two or six between them in B. In particular these exclusions hold when each Z site has a direct edge to a common real exterior vertex and the resulting graph is dyadic-free.

Some two distinct sites of R have an actual nonconstant simple path-length menu in B whose difference gcd is one or two. There is no degree bound, size threshold or order-minimality assumption. Only the tips are specified here, and both may be chosen. This assertion concerns the gcd of a **single** pair's menu.

**Additional real ports of arbitrary degree.** Equivalently, let T be any set of at least two real vertices, with the two- and six-step prohibition required only for the bivalents outside T. Some pair from T works. If T contains at least two bivalents, apply the claim with R the bivalents in T. Otherwise choose any two sites of T including its unique bivalent if present. The [zero-exception clean strand theorem](clean_strands.md#decomposition-and-clean-pieces) applies directly at these terminals. Every other bivalent belongs to Z, and the terminal completion is 2-connected. Failure would make B a path. The [fixed-entrance theorem](fixed_mixed.md) gives a separate shorter proof outside cycles.

### When B is a cycle

On a cycle of length n put
\[
                h=(n-1)/2\quad(n\text{ odd}),\qquad
                h=n/2-1\quad(n\text{ even}).
\]
A pair at this separation has a difference of one or two using the two arcs. If no R pair works, R is independent in the graph joining positions at separation h. Z is independent at separation two. Each of these bounds gives at most half the sites. For odd n this is already impossible by rounding. If \(n\equiv2\bmod4\), the separation-two graph is two odd cycles, giving strict inequality for Z. If \(4\mid n\), h is coprime to n. Equality for R on the separation-h cycle requires one whole parity class of the original cycle, since h is odd. Its complement cannot be independent at separation two. This proves the cycle case.

## 1. A cycle with approaches from one real site

Suppose for contradiction that no pair works in B. Each distinct R pair then has all its lengths in a single residue modulo some integer greater than two, allowing the integer to depend on the pair and a constant menu to use any modulus.

Consider a cycle C presented as three or more real strands between consecutive distinguished vertices, called anchors. The interior sites of each strand are bivalent in B. Suppose there is a site \(s\in R\) outside C from which **each** anchor can be reached by a simple path meeting C just there. The paths to different anchors are separate tests. Then **all the strand interiors on C lie in Z**.

In fact, suppose w in one strand interior lies in R. Put \(n=|C|\). In the even case consider the two sites at separation \(n/2-1\) from w. Neither can be an anchor, since the corresponding approach from s followed by the two arcs to w gives an s,w difference of two. Neither can be a real bivalent in R, since its own two arcs to w have difference two. Thus both are in Z, contradicting their mutual separation of two.

In the odd case take a modulus \(g>2\) for the pair s,w. For every anchor v let \(d_v\) be the directed cyclic distance from w to v in one fixed orientation of C. Then
\[
                               g\mid n-2d_v
\]
by taking the two arcs with the same approach. Hence g is odd, and g divides all differences of the \(d_v\). To check the wraparound, the gaps between anchors away from w are therefore multiples of g. They include all the strands except the one containing w.

Write \(\ell\) for the remaining strand length and i for w's position from one of its ends. Since the other strands have lengths divisible by g, \(g\mid n-\ell\), and hence
\[
                               g\mid \ell-2i .
\]
The same argument is available at **every real strand interior**, with its own odd divisor greater than one. In particular, if m is the length of any *other* strand, then
\[
           \text{a real site at position i in a length-\(\ell\) strand}
                  \quad\Longrightarrow\quad
                      \gcd(m,\ell-2i)>1 .                        \tag{1}
\]
Here gcd with a negative entry uses its absolute value.

The mere existence of one real interior makes a unit strand impossible. A length-two strand would have to contain every real interior since no odd divisor greater than one divides two. The remaining strands then have lengths at least three by that real site's divisor and have only Z interiors. Two successive such strands would give Z sites at distance two across their common anchor. There are indeed two successive ones since there are at least three anchors. Any even strand of length at least four has two interior sites of imbalance \(\ell-2i=\pm2\); they must both be Z, again at distance two.

Thus all lengths are odd and at least three. If two lengths satisfy \(\ell\ge m+4\), the two positions in the longer strand of imbalances \(m-2,m+2\) are interior. Both imbalances are coprime to m, so both sites are Z by (1), yet again at distance two. Hence at most two lengths occur. Since n is odd there are an odd number of strands, and two successive ones have the same length \(\ell\). Their two interior neighbors of their common anchor are Z by (1) since \(\gcd(\ell,\ell-2)=1\). This final contradiction proves the assertion on C.

## 2. Parallel strands

Suppose B is not a cycle. The case \(|R|=2\) follows from [clean strands with no internal exceptions](clean_strands.md#decomposition-and-clean-pieces), using those two sites as terminals. Indeed a common congruence modulo any \(g>2\) would require B to be a path of at most three edges. Hence we may assume \(|R|\ge3\).

Choose \(s\in R\) and suppress **all** bivalents, remembering the physical strands. As in [the piece reduction](movable_step.md#the-piece-containing-the-switch) the resulting multigraph is loopless, of minimum degree three and connected after any one vertex deletion. Designate the strand containing s as virtual. The other strands can be used as actual edges of the suppressed graph with private interiors.

For any two parallel nonvirtual strands with ends x,y, the site s has private approaches to x and to y by connectivity after deleting the opposite site. These approaches avoid both open strands. On an even cycle of two such strands the two-antipode argument of Section 1 works without change. On an odd cycle of two strands containing a real bivalent the divisibility argument works up to and including (1). Again no unit strand or even strand of length at least four is possible. Thus the even strand has length two. All sites interior to the odd strand are Z since its companion has length two. Its length is therefore at most three by the two-step prohibition. We have lengths two and three, with at most one real interior.

Whenever both strands have only Z interiors, each has length at most three. They cannot both have length at least two by the two-step test at x. They cannot both be direct edges by simplicity. Thus in all remaining cases the two strand lengths differ by one or two, and besides s there is a further site \(t\in R\) outside the union of the two strands. Disjoint links in B between \(s,t\) and x,y avoid the open strands since both ends x,y are occupied. Append either strand, giving the forbidden variation for \(s,t\). Consequently there is no parallel pair of nonvirtual edges.

## 3. A clean innermost piece

Ignore a possible nonvirtual edge parallel to the virtual one. The graph is simple, 2-connected and has at least four sites: with two sites we would already have found two parallel nonvirtual edges, and every nonpole retains degree at least three. Apply [the same reduction](movable_step.md#the-piece-containing-the-switch) to obtain a simple 3-connected graph J with virtual edge uv and all its other edges real strands of B. At a separating pair keep a component containing neither current pole together with its incidences to the pair and a new virtual edge between the pair. All nonpole degrees are preserved. The new graph is simple and 2-connected and still has order at least four, so the order-decreasing reductions end.

In the expansion F of \(J-uv\), only u,v can have incidences outside F. The original real bivalent s remains outside F. Thus s has an approach to either pole up to its first contact with F, by 2-connectivity after avoiding the other pole.

Take any peripheral cycle in J avoiding v. Each original vertex z of that cycle can be reached privately from s. In fact in the connected complement take a path from v to the last step into z; this is possible since the cycle is induced and z has degree at least three. If the path uses the virtual edge, take only its suffix from u and approach u instead, also allowing \(z=u\). Every uncontracted edge in this approach is then an actual strand. The same proof applies for peripheral cycles avoiding u.

By Section 1 the strand interiors of these cycles consist only of Z sites. Every nonvirtual edge of J belongs to one such cycle, by the [decomposition avoiding one vertex](movable_step.md#a-cycle-decomposition-with-one-vertex-avoided). Thus F has only Z bivalents apart from its poles, and **every** remaining real bivalent of B is outside F. The [clean strand theorem](clean_strands.md#decomposition-and-clean-pieces) applies since the pole completion of F is 2-connected and F retains the two- and six-step exclusions. F is not a path. Therefore its u,v path-length menu has difference gcd one or two. Connect s and any other real bivalent t to u,v by disjoint first-hit links in B, which miss the open interior of F. They extend every such u,v option with the same translation to the fixed pair \(s,t\), proving the claim.

The proof does not select s in advance for the final pair and does not require the paths of its many tests to coexist. The result gives a difference gcd and does not by itself license an individual step of one or two in that menu. [Finite controls](check_mixed_movable.py) and [receipt](check_mixed_movable.txt) test the cycle and graph cases.
