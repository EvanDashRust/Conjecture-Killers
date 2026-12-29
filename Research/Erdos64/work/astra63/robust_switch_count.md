# Four-port switches that remain useful after a small edit

29 December 2026 UTC. This adds a type of nonlocal change to [the ordinary width test](local_width_or_modulus.md). It uses the [connected-count theorem for switches](turn_switches.md#the-exact-list-for-one-common-difference). A local change having two uses on the path may reverse a large intervening interval. We do not require that the order or orientation of the two visits survive an edit.

## A measured family

Take a simple s,t path P. A piece has two disjoint closed subpaths of P with four distinct ends. Its support includes these subpaths and meets P only in their vertices. In state zero we use the old subpaths. In state one we use two vertex-disjoint paths pairing the four ends **differently**, in the same support. For a family take pairwise vertex-disjoint supports, using no terminal in them. State one has a common signed change \(d=1\) or \(d=-1\) in total price of the two passages. There is no hypothesis on which pairing it uses. The unused parts of a piece in either state are irrelevant.

Close P by a separate formal edge between its terminals, only to test connectedness. For n pieces let c be the number of circuits with every piece in state one and set
\[
                                  r=n+1-c .
\]
This number is nonnegative since a change of one pairing alters circuit count by at most one. All choices giving one circuit produce genuine simple terminal paths by omitting the formal edge.

All changes \(d\cdot 2j\) for \(0\le 2j\le r\) are available. Indeed apply [the switch formula](turn_switches.md#the-exact-list-for-one-common-difference) with the connected base state. The formal count runs through every integer, or every even integer, from zero to r as specified there. State labels can be reversed throughout for \(d=-1\). Alternatively, using its formula (2), the symmetric binary matrix of the alternative pairings relative to the old tour has rank r. It has nonsingular principal submatrices of all even orders up to r, giving exactly the asserted choices.

## Stability of the count

Take another simple path \(P'\) at the same terminals and set \(m=|E(P)\triangle E(P')|\). Discard any piece with an old subpath edge missing in \(P'\) or a new vertex of \(P'\) meeting that support off its old subpaths. At most \(2m\) pieces are lost. Each remaining subpath is traversed intact, since the internal vertices already have both path edges. State one therefore still has exactly the original price change.

Turn the discarded pieces back to zero on P, increasing c by at most \(2m\). Now compare the two circuit systems with exactly the surviving switches turned on, on P and on \(P'\). Their symmetric difference has at most m edges. Indeed both original paths lose the same intact subpaths, add the same replacements and have the same closing edge. The number of connected components containing edges changes by at most one per edge deletion or addition. On both complete systems this component count equals the number of circuits, since the physical choices are all vertex-disjoint and use fixed simple paths. Thus the new r is at least
\[
                               r-5m.                            \tag{1}
\]
In particular a linear r still supplies a linear step-two progression, of the **same sign**, on every path at edit distance \(o(p)\) when the terminal maximum is p. There is no assertion that the admissible subsets of switches are unchanged.

## Application to the two parities

Let \(U(P)\) be the maximum of r over all the above families, with either common choice of d. In [the local width criterion](local_width_or_modulus.md) one may replace the hypothesis \(r(P)\ge\delta p\) of that note (counting ordinary one-arc supports) by the weaker hypothesis that on every path of length at least \(\alpha p\) **either** that count **or** \(U(P)\) is at least \(\delta p\). Indeed in the second case (1) supplies the even changes (2) of that proof with the same sign under small edits. All subsequent uses of these changes are on one path at a time.

Consequently in a denial sequence of sublinear ordinary interval width, the exceptional path there can be chosen with \(U(P)=o(p)\) as well as \(V(P)=o(p)\). Use \(\max(U(P),V(P))\) in its final minimization. Both conclusions hold also on all paths at distance \(o(p)\).

## The remaining order at small rank

Suppose the two visits in each piece are separated by at least \(s\to\infty\) edges in P. In a family on the exceptional path with \(n=\Omega(p)\), apart from \(o(p)\) exceptions the pieces must occur in long repeated sequences, in either order. Here is the precise structure.

In the closed path use the 2n intervening portions, called connectors, between successive occurrences of pieces. They have positive lengths, and their total length is at most \(p+1\). After switching all pieces, every circuit uses at least one connector. A circuit using just one joins two occurrences of one piece. Except for the one connector possibly containing the formal edge, that connector has at least s edges. Hence the number \(c_1\) of one-connector circuits is \(o(p)\).

Writing \(c_j\) for the number with j connectors, we obtain
\[
                 \sum_{j\ge3}(j-2)c_j=2n-2c+c_1
                                      \le 2r+c_1=o(p).
\]
Thus all but \(o(p)\) connectors lie on two-connector circuits. When \(n>1\) each such circuit joins two **different** pieces, since both visits of one piece cannot be the only visits on the old circle. Its two connectors pair the two old occurrences of one piece with the two of the other, because the new transition connects opposite old occurrences.

Form a multigraph on the pieces with an edge for each two-connector circuit. It has maximum degree two and total deficiency from degree two \(o(p)\). Each internal piece on a path component has both its occurrences incident with one connector to the predecessor and one to the successor. Thus the path component is traversed in the old order as two strings, possibly in opposite orientations. Any cycle component uses all the connectors at all its pieces and so would be the whole family by connectedness of the original circle. In that case break it at one edge. Cutting also at a possible formal-edge connector, we get \(o(p)\) strings of pieces, each appearing twice as consecutive occurrences along the old path, allowing the reverse order on a second occurrence. Thus any fixed upper bound on string length accounts for only \(o(p)\) pieces. This is an order statement, with no new switching choice assumed in a long aligned string.
