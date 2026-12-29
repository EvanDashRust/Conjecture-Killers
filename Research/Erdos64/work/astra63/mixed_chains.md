# Direct, short and long connections in a simple pentagon quotient

29 December 2026 UTC. Finite proof combining [three-port links](three_port_links.md) with [chains of triangles](nonisolated_chains.md). Short and long alternatives can coexist at a three-terminal piece.

## 1. Physical statement

Take a nonempty finite family of disjoint pentagons in a simple graph. Their sockets are covered by disjoint parts of these kinds. All interiors avoid the pentagons and the interiors of other parts. Within a single pair its path options may overlap.

* A direct pair is joined by an edge outside the pentagons. A private short pair offers paths of lengths three and four. A private long pair offers all lengths from five through seven.
* Three sockets can send seams to distinct corners of one triangle. Alternatively let two sockets send seams to distinct corners of a triangle, join its third corner by a seam to a second triangle and send the third socket to a different corner of the second triangle. The third socket in the latter construction is called slow.
* For a collection of sockets use one triangle per socket and a graph of seams of degrees one or two on the triangles, as in the nonisolated chains theorem.

Draw a graph Q on the pentagons. Include one link per pair, all three pairwise links of a triple and one link for each seam between triangles in the last kind. Attach to each link its actual sockets and a number d. The direct, short and long types have \(d=0,1,2\) respectively. A triple gives short links except that links using a slow socket are long. Links in the last construction are long. Each link of type d offers all lengths
\[
                         1+2d,\ldots,1+3d.
\]

**Theorem.** Suppose Q is simple, and at every socket supporting a long link the two adjacent sockets of its pentagon support only direct edges. Then some physical simple cycle has dyadic length at least four.

**Application.** Consider a cubic triangle and pentagon factor containing pentagons. Call a triangle with exactly j seams to pentagons a \(T_j\). Suppose each \(T_1\) has a neighbor of type \(T_1\) or \(T_2\). Use the \(T_3\)'s as triples. Keep all \(T_1\)'s with \(T_1\) neighbors as in the last construction. For each remaining \(T_1\), use one adjacent \(T_2\) for a triple with a slow socket. This is injective since a \(T_2\) has just one triangle neighbor.
 The remaining \(T_2\)'s give short pairs. Thus the two stated quotient tests suffice for a dyadic in this factor. Ignored seams are immaterial.

Suppose there is no dyadic. Write \(A=\{2,5\},D=\{3,4\},T=\{2,3\}\) as before. Each pentagon turn uses A for adjacent sockets or D for diagonal ones, including one outgoing unit. Each link adds d copies of T. These choices are simultaneous on any circuit of distinct pentagons whose two used sockets differ at each site. Indeed two uses of a triple would share a socket, as would two links using the same triangle in the last construction.

There are two rules for a repeated socket.

* On a suffix closed from the path endpoint v to a pivot i, avoid a repetition between the closing and outgoing links at i in a triple. If that happens, the third pentagon of that triple is the site immediately following i on the path. Choose this third site as the pivot using the same socket at v. Now it is the incoming rather than outgoing link at the new pivot that uses the triple. Its outgoing link cannot do so, since its sockets on the path differ. Since Q is simple, such a repetition cannot take place on a two-site suffix.
* For a chain of triangles, if two used links share a socket at a pivot, one can bypass the pivot through the corresponding three triangles, as in [diagonal chains](diagonal_chains.md#1-long-connections-and-ordinary-sums). This reduces h, the number of pentagons, by one, and x, the sum of the d values, by one. At the later pivot of a middle circuit we also allow a bypass in a triple. Replace the two links by the remaining link through this triple. This reduces h by one and x by one, or by three if the repeated socket is slow. In the latter case each old link is long.

We will never require a bypass at more than one site of any circuit. No other visited site uses the relevant triangle support, by the distinct-socket condition elsewhere. An occurrence of a bypass in a triple on a three-site circuit would require two links between its other two distinct sites, one outside the triple. This is impossible by simplicity.

## 2. Paths and prices

Choose a longest oriented simple path, minimizing the number of D turns among ties. Every A is allowed. At a D require either eight immediately preceding direct edges with seven intermediate A turns, or the following permission E from the [diagonal chains proof](diagonal_chains.md#2-the-path-rules).

At the last site s of E, let \(p=s-2\). The entrance to p is long, the path links from p to s are both direct and the old turn at p is A. A direct shortcut from p to s makes an all-A direct triangle with those two links. At s use the D exit adjacent to the shortcut. A complete E on a circuit supplies the row
\[
                  (A+A+D)\cup(D+A)=\{5,6,7,8,9,10,11,13,14\}.
\]
The second choice uses the shortcut instead of the original two links. It has a D turn at p because the two exits there are both adjacent to its incoming socket. These sections are disjoint. Their internal links are direct and the shortcut only removes an intermediate pentagon, so all choices are independent of the external connections. Every internal turn of the path uses distinct sockets and is incident with links whose d values sum to at most two.

Test A exits at v, and later an exit completing E. Each test closes to an earlier pivot by maximality, making any triple adjustment of Section 1. Price the complete E sections strictly after that pivot, including a section ending at v when tested. Let f count them. Let r count remaining old D turns strictly inside, and q include also a possible forward D at the pivot. Use h and x after any chain bypass, and write
\[
 n=h+x,\qquad w=h-x,\qquad W=w+f.
\]
The minimum L and maximum R are
\[
                      L=2n+q-f,\qquad R-2L=W-3q.             \tag{1}
\]
If \(x\ge2\), or \(x+q\ge2\) with \(f=0\), the sum is a full interval. No complete E occurs with \(x<2\) since its entrance is long. We use the ordinary small tests of [mixed links](mixed_links.md#1-ordinary-circuit-tests), including the fact that with \(x=1,q=0\) a miss requires \(h\ge8\) among circuits with \(h\ge3\).

To bound W charge one minus half the sum of the d values at each site, before a chain bypass. The sum gives w. Each complete E contributes at least two to W, including its bonus, since both internal links are direct. Only the pivot can contribute negatively, at worst minus one. Each remaining old D after the first has its long run and supplies seven extra units from the intermediate A turns. For the first, a pivot with positive d on its outgoing link already supplies all seven extra turns before this D. An incomplete E would require a direct pivot departure. Thus
\[
                 W\ge 2f+
                 \begin{cases}-1&r=0,\\7(r-1)&r\ge1.\end{cases}            \tag{2}
\]
A chain bypass preserves w. With a bypass the pivot has no D, \(x\ge3\), and (2), with the extra seven when \(r\ge1\), forces a hit. Here and below a full interval misses only if the power P just below L satisfies \(2(L-P)<3q-W\). This also excludes \(r\ge2\).

At \(x=0\) at most one D survives. At \(x=1\), \(h\ge3\) by simplicity and all turns must be A. At \(x\ge2\), a miss requires n a power of two at least eight and
\[
             (q,f,W)\ \in\ \{(1,0,0),\ (2,0,0),\ (2,1,3)\}.              \tag{3}
\]
Indeed for \(q=1\) we need \(f=0,\ L-P=1,\ W\le0\). For \(q=2\) we have \(r=1\) and either \(f=0,\ L-P=2,\ W\le1\) or \(f=1,\ L-P=1,\ W\le3\). Each gives \(P=2n\), so \(w=2h-n\) is even. Together with (2) this gives (3). A remaining old D in the last row necessarily precedes the complete E, since after it the full long run would be required.

## 3. Two suffixes satisfying (3)

We compare two distinct exits diagonal at v. These are initially both A exits relative to the incoming socket. Later one can be an exit completing E, with both pivots strictly before that section. The earlier pivot i has the same forward turn in the middle circuit, which uses the path through the later pivot p and the two closing links. At p use the backward turn or the bypass if the same socket is used twice.

Suppose both suffixes satisfy (3). Let d be the cost index of the p closure, \(d_i\) that of the i closure. With \(\ell\) the sum of indices on the segment from i to p,
\[
                   n_i-n_p=p-i+\ell+d_i-d .
\]
A negative difference would be minus one, impossible. For equality there are only three types of middle circuit.

1. \(p-i=2,\ d=2\), the remaining three links direct. This hits with \(x=2,\ h=4\) for all D counts.
2. \(p-i=1,\ d=2\) gives a triangle with \(x=3\). It hits for all D counts. There is no bypass since the p closure is long and the other link there has index at most one. A same-socket occurrence of a triple on this triangle was excluded in Section 1.
3. \(p-i=1,\ d=1\), with the other two links direct. Here \(W_i\) receives one unit from i and a further positive contribution at v, since the incoming edge of v cannot be long in the presence of the short adjacent exit, and is anyway direct when testing E. If v itself is inside a complete E in the i suffix, that E instead contributes three units because its departure is direct. Thus \(W_i>2f_i+1\), contradicting (3). No old E can include i since only complete sections after the pivot are counted.

Assume \(n_i>n_p\). Without a bypass set \(c=d\) and \(b=0\). With a bypass at p set \(b=1\) and decrease d by one to form c, or by two when the repeated socket is slow. Then \(0\le c\le2\) and on the middle circuit
\[
                 n'=n_i-n_p+2+2c.
\]
Its sum is full. Indeed there must be a positive index somewhere. Otherwise all edges through the middle segment and both closures are direct, giving at least eight direct-direct charges at i and following sites, impossible by (3). No E can start in that stretch since it requires a long entrance. A bypass retains at least one positive index. There is a D at v, giving the other required unit increment.

Retain the E sections strictly inside the middle segment. Its counts have \(f'\le f_i\le1,\ 1\le q'\le4-b\), counting v, i, a possible remaining old D, and p when not bypassed. The raw w changes from \(w_i-w_p\) by \(2-2c-2b\) because the bypass removes one site and one or three increments. At most one E bonus is lost when the later pivot cuts an old section. At most one more must be adjusted if one of the exits itself completed E. Thus
\[
                     W'\ge 3f'-3-2c-2b .
\]
Since \(n_i-n_p\) is a positive multiple of eight, \(L'=2n'+q'-f'\) lies \(4+4c+q'-f'\) above a positive multiple of 16. This distance is at most 16. Twice the distance is at least \(3q'-W'\) by the displayed bound and \(q'\le4-b\). Therefore a dyadic is present.

## 4. Forcing a direct tail

Take the two A exits at v, adjusting for a triple as in Section 1. Their pivots \(i<p\) are different by simplicity. Both x values cannot be at least two by Section 3.

**Only the longer has \(x_i\ge2\).** If \(x_p=1\), the shorter has at least eight sites, all A and at most one short path link. The interior sites strictly after p contribute at least five units to the longer count. No complete E could meet these interior sites, since its final D would then be inside the shorter suffix. This contradicts (3).

Thus the shorter is direct. In (3) the longer suffix has at most one spare unit beyond the E contributions of two. With \(r_i=1\) its pivot contributes nonnegatively by the extra-seven observation. Otherwise the pivot can contribute at worst minus one and \(W_i=0\). A complete E ending with a direct departure consumes this spare unit.

No complete E extends strictly past p. It would have to start at p or earlier, since the entrance is long. Its final D would force at least five sites in the shorter direct suffix. At most two sites after p belong to this E, which departs directly. There would be another interior direct-direct charge, impossible. Consequently the shorter suffix must have just three sites by the spare-unit bound, and its turns are all A. The site p cannot consume any further charge or end an E. It must therefore be entered by a long link, since even a short entrance would cost half a unit. Its old turn is A.

This is the permission E at v. Test the specified D exit and adjust for a triple if needed. Simplicity ensures the new pivot is before p. Its suffix has the complete E and positive x. Compare it to the original closure to i. The two exits are diagonal at v and both satisfy (3), contradicting Section 3.

**The longer has \(x_i=1\).** Its turns are all A. If the short link is at the i closure or on the segment up through p, the middle circuit has \(1\le x\le3\) and one or two D turns. At three or more sites this hits. A triple bypass here could only repeat a fast socket with a short incoming link. It leaves one or two T and just the terminal D, still a hit. The bypass cannot leave only two sites by simplicity. If the short link is after p, any positive p closure would give two or three T on the shorter suffix with at most one D, a hit. Thus the p closure is direct and its forward turn A. Its old A forces D backward and the ordinary direct middle circuit hits with two D turns.

**The longer has \(x_i=0\).** The shorter closing edge cannot be long, since \(h_p\ge3,\ x_p=2\) with at most two D would hit. If it is short, its suffix has only A and \(h_p\ge8\). If there is an old D at s strictly inside the longer suffix, i uses A forward. We must have \(p\ge s\). Equality gives the middle circuit one or two D with exactly one T, a hit. For \(p>s\) the middle has at least four sites, with two or three D and one T. A miss requires size six with three D.
 But the two suffixes then have sizes h and \(h-4\), with one D and no T in the longer and one T and no D in the shorter. Their price ranges \([2h+1,5h-1]\) and \([2h-6,5h-17]\) omit distinct residues modulo three. The overlap includes a power at \(h\ge17\), and for \(7\le h\le16\) the direct sums separately exclude a double miss.

If both suffixes are direct, use the ordinary rotation and distance argument of [diagonal chains](diagonal_chains.md#5-direct-tails-and-the-last-two-exits). The reverse tail contains no D and the earlier permissions retain the same edges, so the rotation is legal. Thus in every case there is no old D strictly inside the longer suffix and \(m-i\ge8\), either by \(h_p\ge8\) with a short p closure, or by the direct distance argument using the extra fact that a direct eight-site suffix with at most one D hits.

## 5. The last two exits

Test both D exits under the long-run permission, adjusting any repeated triple at the forward pivot. At a pivot before i use (2) with the terminal D supplying its full seven units. With r earlier remaining D turns this gives \(W\ge 2f-1+7(r+1)\), \(q\le r+2\). Any positive x or complete E now gives a hit, since \(x+q\ge2\) if \(x\ge1\). Any earlier D in a wholly direct suffix also gives a hit. For a pivot at i or later, one or two T from the closure would hit with one or two D at size at least three. Thus the D exits have wholly direct suffixes with A forward turns.

If the p closure was short, pair it with its diagonal D exit at v. The two forward turns are A and the later pivot was old A, making its backward turn D. The middle circuit is mixed with one T and two D, a hit. Hence both original A closures too are direct. The last diagonal-pair argument of the direct proof applies to the four distinct pivots and gives the contradiction.

The [finite arithmetic replay](check_mixed_chains.py) uses the diagonal chains checker, with a [separate receipt](check_mixed_chains.txt). It supplements the written argument and is not a proof-assistant certification. The theorem does not remove the two quotient tests or treat every surrounding graph.
