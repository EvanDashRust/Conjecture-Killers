# Deficit versus expansion through the seventh power

1 January 2027 UTC. This extends [stable escape](stable_escape.md) by replacing the long all-purpose price interval with [short two-link queries](short_routing.md). The high-degree charge uses the **same actual exterior vertex** on two different arms. We lose no square of the size of the omitted set to high-degree exceptions.

## 1. Statement

Let G be 2-connected, simple and dyadic-free, of order \(n\le2N-1\), with N the [one-defect minimum](../astra63/terminal_comparison.md#exact-reduction), possibly infinite. Write d for the number of its bivalent vertices. Let \(t\ge1\), \(L=\ln(2n)\). Suppose
\[
             \text{vertex expansion}\ \ge1/t,\qquad
                    t^7L^{10}=o(n),\qquad d=o(n) .
\]
On every such growing sequence
\[
                           \boxed{dt/n\longrightarrow\infty.}       \tag{1}
\]
For example this applies down to expansion \(n^{-1/7}\ln^2(2n)\). It implies, in particular, that for every fixed C there is a finite threshold above which a 2-connected region with \(d\le Cn/t\) and sublinear deficit is impossible in this regime, in the sequence sense of (1).

More precisely, fix any sufficiently large integer h. In [short routing](short_routing.md#1-statement) the output eventually has \(H>h\). In that output a matching of at least \(n/(16t)\) central links each contains at least \(cH\) **original** bivalents in the open slot, with c absolute, independent of h. This is a separate assertion for each fixed h, with its own starting threshold.

## 2. Keeping the smaller order comparisons

Use the notation J,T,A of [short routing](short_routing.md#1-statement), \(Q=V(G)-V(J)\), \(q=|Q|=O_h(t^5L^6)\), and let B be an integer bound \(O_h(t)\) on the individual slot sizes and on a joint with all its hanging groups. Increase B by four for endpoint conventions. In particular
\[
                   Bq=O_h(t^6L^6)=o(n/t),\qquad B=o(n/t).
\]
The guards F of [stable escape §3](stable_escape.md#3-simultaneous-protection-against-bad-folds) are available on Q with this B, for all powers through \(8B\). Their size is \(O(Bq)\). The comparison on Q and those on individual slots are strictly below N.

Suppose first that \(H\le h\). It has a nontrivial odd part by [the link closure](short_routing.md#7-one-actual-path). Now
\[
              |A|=o(n).
\]
Use [stable escape §4](stable_escape.md#4-the-stable-modulus-cannot-stay-bounded), with the following price check for the change in routing. A clean matching link off F supplies a power spoke of cost a to an actual \(v\in Q\), with \(2a\) divisible by the two-part of H. Two records with the same v, corrected position and a modulo H allow opposite approaches by [the two-link test](two_links.md#2-application-to-real-central-links). Here take the skeleton size cutoff in that test large enough to cover \(O_h(t^2)\) sites off the giant, permissible since \(|A|=\Omega_h(n/t)\). The price \(2a\bmod H\) recurs among powers of two with period at most h after the two-part threshold. Take a dyadic P in \([2M,2^{h+9}M]\) in that residue, with \(M=\lceil t^3L^5\rceil\). The two approaches and spokes have total price \(O_h(t)=o(M)\), so the required remaining length is in the short interval. Its residue is correct by [the opposite orientations](two_links.md#2-application-to-real-central-links). Exclude the two slot interiors and v. This is precisely a permitted query, **including when v belongs to the larger graph used for routing**.

Consequently in any matching at most \(qH^2\) links miss F and have no original low interior site. The maximal matching endpoint argument of stable escape §4 now applies unchanged. Explicitly remove Q and all endpoints of a maximal matching, an \(o(n)\) set. Each remaining component has at most one anchor. For fixed b at most \(n/b\) components are larger than b, at most d others have an original bivalent, and the rest project at power prices through \(b+1\) on the removed sites by folding all exterior neighbors of the component. This costs \(o_b(n)\) components. Letting b grow after the upper limit bounds the anchors as stated.

## 3. Using the same exit in either direction

Group the components of \(J-A\) by their one incident anchor or their two incident anchors. In the latter case they belong to one T slot. Thus one group has at most B sites. We call a group rich if some connected full two-contact piece U **inside a component of the group** has a true transit menu covering all residues modulo H. The two contacts themselves may lie outside the group. Incidences here are in G.

**Claim.** At most q groups are rich.

To see this let W be a component containing such a U, and take a site \(w\in U\). If W sees two anchors x,y, let F' be the through graph of all x,y paths with open interior in W, omitting any direct edge. If w belongs to F', a path through it permits every substitution inside U since neither endpoint belongs to U. This contradicts the fixed residue of paths between the two anchors in J. Thus w lies in a component off F' with just one joint a on F'. The terminal block chain of the graph induced by W and its two contacts with the direct edge omitted gives this assertion. The joint is internal, since W is connected and contains through sites.

Let V be that hanging component. Its only outside sites in G are a and sites of Q. If W sees just one anchor a, use \(V=W\) instead. There is a path from a to **one actual** \(v\in Q\) through w, staying inside V until its last edge. Indeed G is 2-connected. Merge the Q exits temporarily to a sink, drop duplicate incidences and complete a to that sink by an edge. The completion is 2-connected by the [one-exit argument](stable_escape.md#2-actual-exits-have-a-missing-phase), so a fan at w gives this path and the last edge specifies v. In the two-anchor case choose an x,y through path in F' containing a. Prepend the approach from either end to a. The approaches miss V and give simple paths.

Each resulting path goes through w and has endpoints off U. Thus it uses the whole passage through U. It can use **all** substitutions, because the two contacts are the only exits and simplicity precludes visiting either again. This argument works even without an advance decision as to where the two contacts lie. After substitution the paths still have the same anchor start and the same external end v. Their internal vertices are in W. The last assertion follows because both the original interior and U are there. All prices are at most \(B+1\).

Assign this v to the group. If two different groups get the same v, choose one anchor in each with distinct endpoints and a usable return. For two links apply [two links §1](two_links.md#1-a-finite-four-choice-theorem). For a one-anchor group and a link choose distinct ends, possible since either end of the link works. Two one-anchor groups already have distinct starts. With at most one link disabled the anchor test holds by 3-connectivity. The two approaches through v are private and use that label just once. Each can supply all residues. Choose their price sum so the remaining length to a dyadic in \([2M,4M]\) has the prescribed return residue. It is in range for every such choice. Forbid both groups and v and use [short routing §1](short_routing.md#1-statement). The resulting physical cycle is dyadic, proving the claim.

Equivalently, if the two group traversals at a common label have only partial residue sets, the sum test need only meet the prescribed phase at one usable orientation. The [two-sign estimate](two_links.md#3-paying-for-the-actual-deficit) applies to a common exit menu with the two approaches fixed. The full-residue version above costs at most \(Bq\) sites in all, even for unbounded degrees.

## 4. Ruling out the small modulus and paying for the large one

The rich groups have total order \(o(n)\). Split the remaining components into at most four batches, each with at most \(n/3\) sites. Augment each with all anchors and Q, of order \(o(n)\) by §2. The resulting induced graphs are strictly smaller than N. Mark the added sites and original bivalents. Every other star is intact. An unmarked connected two-contact piece is contained in one nonrich component and would have all residues if it had \(h-1\) independent unit changes. Thus [the local marked bound](leaf_choices.md#2-marks-and-arbitrary-damage) gives order \(O_h(1+|A|+q+d)=o(n)\) per batch. This is impossible. It proves \(H>h\) eventually.

For the other outcome apply [the guarded path estimate](stable_escape.md#5-a-path-pays-for-a-large-modulus). All that estimate needs is (1) of short routing, the slot size bound B, and the power protection through \(8B\) of §2. In particular it does **not** need the odd-factor conclusion or any prescribed long return. After removing \(O(Bq)\) anchors touched by the guards, every simple path P of r T links satisfies
\[
                      Hr\le C_0(B+\sum_{e\in P}d_e),
\]
with \(C_0\) absolute once h exceeds an absolute constant. Here \(d_e\) counts the original degree-two sites in the open slot. A maximal matching on the links with \(d_e\ge H/(2C_0)\) now has at least \(n/(16t)\) members by [the forest separator argument](stable_escape.md#6-a-matching-charged-to-the-original-graph). Indeed the extra separator costs \(O(Bq+B)=o(n/t)\), and the expansion used for this last comparison is the **original** \(1/t\). Thus \(dt/n\ge h/(32C_0)\) eventually for each sufficiently large fixed h, proving (1).

For a region with a hypothetical upper bound \(d\le n/g(n)\), \(g(n)\to\infty\), the conclusion is uniform in that class. No effective rate of divergence in (1) is asserted. In particular an inverse-polylogarithmic expansion with a larger inverse-polylogarithmic deficit fraction is not ruled out just by comparison of the powers at equality. The [cover argument](core_transfer.md) handles a separate minimality hypothesis.

[Exit and charging controls](check_escape.py) and [receipt](check_escape.txt) enumerate actual paths from both possible starts in the 2-connected atlas, lift independently selected arc changes, test [the one-end charge](seventh_separator.md#2-a-decomposition-at-an-expanding-node) and check two-image losses on synthetic offers. They do not prove the limiting or comparison inputs.
