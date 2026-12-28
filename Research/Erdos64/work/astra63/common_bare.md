# What a common bare edge of all power paths forces

Use a least-order weak singleton failure B as in [cut compensation](cut_compensation.md) with no terminal price \(D-2\) for a dyadic D. The terminals s,t are nonadjacent and have no common neighbor. Here b is any **physical edge**. There is no large-gap hypothesis.

**Statement.** Suppose every terminal path of power length uses b. Then b is internal and for a single dyadic \(D\ge8\) all of the following hold.

* B has an s,t path of length D using b.
* B has a cycle of length \(D-2\) using b and omitting at least one of s,t.
* At that same power, either B has an s,t path of length \(D-1\) using b, or B has a cycle of length \(D-1\) using b and omitting at least one of s,t.

These are simultaneous assertions about the power and the edge, not disjointness assertions. In particular, if b does not lie on a cycle of the second kind at any such power, there is a power terminal path avoiding b. In applications to a **bare logical edge**, the proof needs a merger. Merely adding the marker would give order n, not an automatic smaller weak interval.

## Proof

Merge s,t, obtaining a simple graph J with one vertex z of degree four. Any dyadic in J switches the two old neighborhoods there and opens to a power path in B. Such a cycle exists by N. Deleting any one incidence of z leaves minimum degree two with at most one bivalent, hence still gives such a cycle. This rules out an edge at either terminal as b.

Write \(b=uv\). The graph \(W=J-b\) has no dyadic by hypothesis, and only u,v might be bivalent. Thus they both are bivalent by N, W is connected, and it has a u,v interval \([l,2l+3]\) by the smaller-order block-chain argument. In particular \(u,v\) had degree three in B. Choose
\[
                          D\in [l+3,2l+4]\cap\mathcal D.
\]
This is possible since the interval starts at least at four and its excess is minus two. Then \(D-3,D-2,D-1\) all occur in W. Restoring b, each price r gives a simple cycle in J of length \(r+1\). If z is used switching its two original sides, opening gives a terminal path of this length in B. Otherwise this is an actual cycle in B missing at least one terminal. At \(r=D-3\) the switching case is impossible by no hit. At \(r=D-1\) the nonswitching case is impossible by dyadic exclusion. The middle price gives the alternative. Since \(D-2\) is a cycle length, \(D\ge8\).

## Angular strengthening at a site of surplus

Any additional incidences or vertices can be deleted from W before the comparison as long as the retained graph is nonempty, still contains u,v with degree at least two and has all other retained degrees at least three. This retains all conclusions, using J solely to restore b at the end. In particular if one side of a proposed common edge is not cubic, the original W is already impossible by N.

If the common edge lies on no cycle avoiding s and no cycle avoiding t, it cannot exist. More specifically this test rules out an edge common to all power paths whenever all its even cycles avoiding one of the terminals have lengths other than \(6,14,30,\ldots\), or whenever their corresponding powers cannot be attained by a terminal path at that edge. It does not show all bare edges are avoidable.
