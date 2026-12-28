# Swapping a terminal join for a deleted slot

Work at a [least-order weak singleton failure](bounded_gap_singleton.md) X, of order \(n<N\). Its two bivalent terminals s,t are nonadjacent. The other sites have degree at least three. Its opening is rigid. All smaller ordinary bodies pass the additive test, with raw through intervals of excess at least three. Do **not** initially assume that \(2+L(X)\) misses a dyadic.

Let g be **any** nonbare slot of this opening with anchors u,v and open order m. Write \(X-g\) for removal of all the open material and edges of g. Fix one of its intervals
\[
                       [a,2a+c],\qquad c\ge1,\quad w=a+c .
\]
The smaller-body construction permits \(a\ge2,\ w\ge5,\ m\ge6\). Indeed a child has no direct terminal edge by the parallel test, raw interval \([l,2l+3]\) with \(l\ge2\), and thus order at least eight. With k children and at most \(k+1\) ordinary joins the interval can be taken with width at least \(5k\) and excess at least \(2k-1\). Use the full interval before any truncation.

## The two tests

For \(j=1\) join s,t by an edge in \(X-g\). For \(j=0\) identify them. In the latter test if they have a common neighbor there, the first alternative below already holds with price two. Otherwise write Y for the comparison graph. The following are alternatives for **each** j.

1. Some simple s,t path in \(X-g\) costs \(P-j\) with P a power of two. Except for the common-neighbor case one can use \(P\ge4\).
2. For every two integers \(r,d\ge0\) with \(r+d\le w,\ 2r+d\le c+5\), some **one dyadic** D supplies all the terminal prices
   \[
                    [D-j-r,D-j+d]
   \]
   through g. D may depend on \(r,d\). All choices in this interval use the very same exterior flanks to g.

For example the interval in the second alternative can include the entire triple \(D-2,D-1,D\) by taking \(r=2-j,\ d=j\). Thus if no dyadic carries this triple in X, **each nonbare slot can be avoided separately** by both kinds of power witnesses. In particular, if the actual \(2+L(X)\) has no dyadic, then every nonbare slot is missed by an s,t path of length D and by one of length \(D'-1\), both powers at least four. This is a statement in the physical graph and hence also about the projected terminal routes. There is no requirement of one path avoiding all such slots.

## Proof

The order of Y is \(n-m+j-1<n\). The edge addition is simple by the omitted marker and the merger by nonadjacency and the common-neighbor test. Deleting the real slot leaves all its nonmarker anchors with at least two incidences. Each marker end loses at most one, since a slot there has an ordinary lead. The join restores the degree condition except possibly at u,v, which are distinct because the omitted edge is the only skeleton edge between s,t. For a merger, even if one of u,v was s or t, the merged vertex has at least three incidences. All unaffected internal stars remain full. The comparison is connected since g was not a bridge of the opened atom.

Every dyadic in Y must use the new edge or switch between the two old neighborhoods at the merger. Opening it gives alternative 1. Otherwise both u,v must be bivalent by N, and the ordinary block chain between them has raw through interval \(J=[p,2p+3]\) by smaller order. There are no hanging branches by the one-defect comparison. Each nonbridge has two bivalent chain ends, and at most \(k-1\) real bridges separate k nonbridge blocks, with no consecutive bridges. This argument also works after further deletions from Y provided the two designated anchors survive with degree at least two and every other remaining site has degree at least three. In that case mark no new low vertices.

Form
\[
                         I'=[a+r,2a+c-d].
\]
This is nonempty and \(E(I')=c-2r-d\ge-5\). Thus \(I'+J\) has excess at least minus two and minimum at least three. It contains a dyadic, because between consecutive powers the largest possible interval excess is minus three. Fix one representation \(D=z+y\), \(z\in I'\), \(y\in J\), and one actual simple u,v path of cost y in Y.

If the path opens to an unchanged u,v return in \(X-g\), adding a g passage of price z gives a physical dyadic cycle in X, impossible. This includes a visit to the merger using only the incidences of one preimage. Otherwise remove the joining edge or split the merger. This leaves disjoint exterior flanks of total cost \(y-j\) from the two marker ends to the two g ends in some order. If a g end was a merged site, remember its original preimage. An incidence from the opposite side then means a switch, with a trivial flank. No other intersection is possible by simplicity in the comparison. Inserting each price of \([z-r,z+d]\) on g gives the claimed s,t paths, completing the proof.

## Minimum convention and use in a descent

For a [V-minimum](irreducible_singleton.md) write \(k=-E(2+L(X))\). The same proof gives alternative 2 with budget
\[
              r+d\le w,\qquad
              2r+d\le c+4+\min(1,m+1-j-k).                      \tag{1}
\]
Indeed if the dyadic-free comparison chain fails, some constituent fails and the [slot account](irreducible_singleton.md#exact-replacement-accounting) gives
\[
         E(2+L(Y))\ge n-k-|Y|\ge m+1-j-k .
\]
If the chain passes, use one instead. Thus after paying the leads its raw interval has excess at least \(2+\min(1,m+1-j-k)\), exactly enough for the same sum. In particular the triple still works in both tests when \(k\le m+1+c\). This does **not** assume that all smaller comparison graphs pass at this V-minimum. At a least-order failure the stated larger budget holds unconditionally.

If \(2+L(X)\) misses all dyadics, then adjoining the fresh bivalent q with its two ordinary leads gives a genuine one-defect counterexample of order \(n+1\). Since \(n<N\), this entails \(n=N-1\). Conversely a minimum with genuine q need not have its remainder equal to a least-order weak failure. This comparison only applies at such a remainder when its smaller-body hypothesis is licensed. It has no implication that every least-order weak failure misses the target.
