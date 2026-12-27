# Three signed path-length changes suffice for the modules in Pass 250

Independent reviewer's written proof. For the [physical bank in Vivian 254](https://github.com/EvanDashRust/Conjecture-Killers/blob/cbbc9b310b0e1546fa608ad19d108f570c5a9cc3/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-254.md) this gives the missing local divisibility by two. For three and four ports use the apex augmentation proved 3-connected in [the principal audit](pass250_review.md#the-lower-cut-step-and-the-ports). For two ports use setting 2 directly. The ordered arithmetic and controls are separate from formalizing the graph argument. The older [independent review](pass250_independent.md) is pinned to main through 251. The arbitrary-port flow is now reported in 254.

A **comparison** on a graph \(K\) with port set \(P\) is an ordered pair
of simple paths with identical endpoints \(x,y\in P,\ x\ne y\).
Its signed value is the length of the second path minus the length of
the first. Either sign is allowed, and a path can be compared with
itself. Endpoints may differ between comparisons. Only one path from
a comparison is used in any given traversal.

**Lemma.** In either of the following settings, at most three comparisons
have signed values summing to 2.

1. \(K\) is a finite simple graph, \(P\subseteq V(K)\), and adding a
   new apex \(z\) adjacent exactly to \(P\) gives a 3-vertex-connected
   graph.
2. \(K\) is an induced connected cyclic shore of edge cut two in a
   connected simple host \(H\). All vertices of \(K\) have degree
   three in \(H\). No connected cyclic subset of \(K\) has host edge
   cut one. The ports are the ends in \(K\) of the two cut edges.

Thus in both settings the gcd of positive within-pair path-length
differences divides two. In setting 2 this proves the needed gcd statement
without invoking the stronger admissible-path theorem that supplies a
single difference of one or two. The signs are important.

## A fan with prescribed first contact

**Elementary implementation note.** All fan uses below reduce to finding a path through w between distinct roots x,y in a 2-connected graph. Among simple x,y paths take one at minimum distance from w. If the distance is positive, take a shortest approach R from w to the path ending at v. Avoid v to walk from w to a different site on the path, stopping at first contact u. From the last intersection of this walk with R up to u take a simple segment (start with a simple walk). Splice from v backwards along R and then along that segment to u, replacing the old v,u interval. This is a simple x,y path through an earlier site of R, a contradiction. When w is already on a chosen path there is nothing to prove.

In the three-arm use below one can **first** set aside wb. In the 2-connected graph \(G-b\) choose any two different sites of \(C-b\) as roots, take a path between them through w, and truncate its two arms at first contact with C. Restore wb. This supplies precisely the fan needed before rerouting, without a general disjoint-paths theorem.

Work in a 3-connected simple graph \(G\) with a cycle \(C\) and a
component \(U\) of \(G-V(C)\). Put
\[
 A=\{v\in V(C):v\text{ has a neighbor in }U\}.
\]
Then \(|A|\ge3\). Otherwise deleting \(A\) would separate \(U\) from
the nonempty remainder of \(C\).

Choose \(b\in A\) and a neighbor \(w\in U\) of \(b\). The fan form of
Menger's theorem gives three paths from \(w\) to distinct vertices of
\(C\), disjoint except at \(w\). Indeed fewer than three removed
vertices other than \(w\) cannot separate \(w\) from every remaining
vertex of \(C\). Stop each path on its first visit to \(C\). Their
interiors now lie in \(U\), and all three contacts belong to \(A\).
Force one arm to be the single edge \(wb\). Replace the arm ending
at \(b\) if present, or replace any one if \(b\) is absent. This
introduces no new intersection.

There is also the following freedom in the **other two arms**. If a
desired contact \(d\in A\setminus\{b\}\) is missing, start at \(d\),
enter \(U\) via a neighbor and follow a simple path in \(U\) toward
\(w\). Stop at the first vertex on the union of those two arms. Keep
the initial portion from \(w\) of the arm met, followed by the reverse
of this new segment to \(d\). When the first encounter is \(w\),
replace either of the two arms. The other arm is unchanged. The new
segment cannot touch \(wb\) away from \(w\), since \(b\notin U\) and
\(b\ne d\). This argument permits the desired contact to be \(z\)
when \(z\) is the apex on \(C\).

## Three attachments along a path

Suppose the cycle contains a designated simple path \(Q\) with endpoints
\(x,y\), and all contacts in \(A\) lie on \(Q\). Choose \(b\) so that
there are contacts both before and after it along \(Q\). After forcing
\(wb\), if both other arms end on the same side of \(b\), reroute one
of them to a contact on the other side as above. The three contacts
are now \(a,b,c\) in that order on \(Q\). Write \(A_1,A_2\) for the
lengths of the arms from \(w\) to \(a,c\), and \(d_1,d_2\) for the
lengths of \(Q[a,b]\), \(Q[b,c]\).

For each of the three pairs \(ab,bc,ac\) replace the corresponding
segment of \(Q\) by the path through \(w\). The arms meet \(Q\) only
at their contacts, so each resulting \(x\)-\(y\) path is simple. Use
the original path as base for the first two comparisons and as the
second path for the third. The signed changes are
\[
 A_1+1-d_1,\qquad 1+A_2-d_2,\qquad d_1+d_2-A_1-A_2 .
\]
Their sum equals 2. The three alternative paths need not be mutually
disjoint. The application below takes the comparisons on three different
copies.

## Proof in the apex setting

Take any two distinct ports \(x,y\), possible since \(z\) has degree
at least three. The graph \(K=G-z\) is 2-connected and has minimum
degree at least two. Take a shortest \(x\)-\(y\) path \(Q\) in \(K\),
and put \(C=Q+yz+zx\). The path \(Q\) is induced in \(K\), hence
\(x\) has a neighbor of \(K\) outside \(Q\). This also holds if \(Q\)
has length one. Choose a component \(U\) outside \(C\).

If \(z\notin A\), all contacts are on \(Q\) and the preceding three
comparisons work. Otherwise choose any \(b\in A\setminus\{z\}\).
Force one arm to be \(wb\) and one of the other arms to end at \(z\).
The remaining arm ends at some \(c\in Q\) different from \(b\).
Reverse \(Q\) and interchange the names \(x,y\) if needed so that \(b\)
precedes \(c\).

Let \(t=|Q[b,c]|\), \(A_2\) the length of the \(w\)-\(c\) arm, and
\(q\) the last vertex before \(z\) on the \(w\)-\(z\) arm. The vertex
\(q\) lies in \(U\) and is a port of \(K\), distinct from \(x,y\).
The subpath from \(q\) back to \(w\) stays in \(K\), meets the other
arms only at \(w\), and may have length zero if \(q=w\). In particular,
the arm to \(z\) shares \(w\) with \(wb\), but cannot use \(b\) or
the edge \(wb\). The point \(b\) is a different first contact on \(C\).

* Compare \(Q\) with the \(x\)-\(y\) path replacing \(Q[b,c]\) by
  \(bw\) followed by the \(w\)-\(c\) arm. The signed change is
  \(1+A_2-t\).
* For endpoints \(q,y\), use the common initial path from \(q\) to \(w\).
  The first path continues via the \(w\)-\(c\) arm and \(Q[c,y]\).
  The second continues via \(wb\) and \(Q[b,y]\). The signed change is
  \(1+t-A_2\).

Both are comparisons of simple paths in \(K\) by the disjointness just
proved. Their sum is 2. The cases \(b=x\) and \(c=y\) allow empty
prefixes or suffixes and do not change the count.

## Proof in the two-port setting

Every nonempty subset \(S\) of \(K\) has physical cut at least two.
A zero cut contradicts connectedness of \(H\), since \(K\) is proper.
A one-cut would have a single connected component, necessarily cyclic
because the cut of a full cubic induced forest with \(s\) sites and
\(c\) components equals \(s+2c\). Consequently any connected cyclic
two-shore inside \(K\), including \(K\) itself, has no internal leaf.
Deleting such a leaf would leave a connected cyclic one-shore. Its two
cut edges therefore give two distinct internal degree-two vertices.
All other vertices have internal degree three. Each such shore has at
least four sites by simplicity, cyclicity and the even degree sum.

Select an inclusion-minimal connected cyclic two-shore \(L\subseteq K\),
and denote its two ports by \(x,y\). Add a marker edge \(xy\), temporarily
allowing a second copy. The resulting cubic graph has no cut of size
at most two. Indeed, choose a nonempty proper side \(S\subset L\)
containing at most one of \(x,y\). Its cut in the restored graph equals
its physical cut in \(H\). If this were at most two it would equal two,
be connected since two components would each require at least two
edges, and be cyclic by the forest count. This contradicts minimality
of \(L\). A parallel marker would give a cut of size two on the proper
set \(\{x,y\}\), so the graph is simple.

A simple cubic 3-edge-connected graph is 3-vertex-connected. A single
deleted vertex cannot feed two component cuts of size at least three.
With two deleted vertices there can be only two components, both cuts
equal to three, and the deleted vertices nonadjacent. One deleted vertex
sends at least two edges to a component. Adjoining it to that component
gives a cut of size at most \(3+3-4=2\), impossible.

Use the restored graph for \(G\), a shortest path in \(L\) between
\(x,y\) for \(Q\), and \(Q\) plus the marker for \(C\). The cycle has
length at least three since there was no prior edge \(xy\). A neighbor
of \(x\) in \(L\) is outside \(Q\) because \(x\) has degree two in \(L\)
and \(Q\) is induced there. Thus a component \(U\) outside \(C\) exists,
all its contacts lie on \(Q\), and the three comparisons along \(Q\)
use only actual edges of \(L\). The marker is never a physical path edge.

If \(L=K\) this suffices. Otherwise let \(a,b\) be the two ports of
\(K\). Restoring \(ab\) to \(K\) gives a connected cubic multigraph
without a bridge. The marker cannot be a bridge since \(K\) is connected.
Any other bridge would have both ports on the same side, giving a
physical one-cut on its other side. A cut vertex would require at
least two incidences into each of at least two components, impossible
at degree three. Removing a duplicate marker leaves all vertex-deletion
connectivity unchanged, so the simple \(K+ab\) is 2-connected.

Pick \(v\in L\setminus\{a,b\}\). A 2-fan from \(v\) to \(\{a,b\}\)
in \(K+ab\) gives a simple \(a\)-\(b\) path through \(v\) avoiding
the marker. Its two arms stop at their first contact with those roots.
The proper \(L\) cannot contain both roots, since its whole cut of two
would then be the two external edges of \(K\), disconnecting it from
\(K\setminus L\). If \(L\) contains neither root, both cut edges of
\(L\) must be used once by this path. If it contains one root, one
cut edge already goes outside \(K\), and the path uses its only other
cut edge. In either case the path traverses \(L\) in one segment
between its two ports. Replace this segment by either member of each
comparison in \(L\). The unchanged portions meet \(L\) only at the
two ports, so these are simple \(a\)-\(b\) paths in \(K\) with exactly
the same signed differences as before.

## Application to the assembly in Pass 250

Suppose \(L_{\rm scale}^{20}\) physically disjoint modules of the above
types are available with all their port stems linked to distinct
reservoirs, also avoiding all other modules and stems outside their
own designated contacts. Here \(L_{\rm scale}=\lceil\log_2 n\rceil\)
and \(D=L_{\rm scale}^5\). Each module has at most \(B_0=5354\) sites.

Choose the comparisons and pad their ordered signed values to a triple
with zeros. A zero slot can use any one fixed simple port path for
both choices. If there is only one nonzero comparison its value is 2
and it can also be used alone. In all cases each entry has absolute
value at most \(B_0\). The sum is 2 so there are at most
\((2B_0+1)^2\) possible triples. No matching of labeled graph types or
port names across modules is needed. For large \(L_{\rm scale}\),
\[
 L_{\rm scale}^{20}\ \ge\ 900D(2B_0+1)^2 .
\]
Choose \(900D\) modules of a single triple. In each group of three,
use comparison \(i\) of module \(i\), for \(i=1,2,3\). A module is
traversed between the same two assigned contacts in both choices.
Changing all three comparisons simultaneously gives exactly +2.
Neither intermediate signed change must be positive. All unused stems
are omitted. Since the regions and external stem interiors were
protected, serial joins through fresh reservoir connectors are valid
for either option.

This yields \(300D\) independent blocks of three modules, with \(100D\)
blocks per route. There are \(300D\) module visits per route. Their
base lengths and intervening connections are \(O(D^2)\) in total under
the source bounds, below \(D^3-30D\) eventually. Adding the same
auxiliary reservoirs, terminal tree paths and two-route parity closure
as in the source gives the exact cycle. The remaining global hypotheses
are audited separately in pass250_independent.md.
