# Flexible local projections give \(17e\le32n\)

**Written proof, 27 December 2026.** This strengthens [the finite local argument](LocalProjection.md) without a computational case check. It uses the three-terminal device in [Flexible](../review/Flexible.md), drawn from the binary method of [Astra's linear pocket](https://github.com/EvanDashRust/Conjecture-Killers/blob/research/erdos64-astra63/Research/Erdos64/work/astra63/linear_pocket.md).

Let \(G\) be a nonempty counterexample of least order \(n\), with the fewest edges \(e\) at that order. Then
\[
 34q-4n=64n-34e\ \ge\ 5a+10x,\qquad q=2n-e,
\]
where \(a\) counts cubic vertices with no high neighbor and \(x\ge0\) is the slack of the high two-edge projection. In particular \(e/n\le32/17\approx1.882353\). No cubic case is eliminated.

## Projection principle

At one fixed length \(D\in\{2,4,8\}\), take a set \(R\) of fewer than \(n\) vertices and a family of labels, each consisting of two or three distinct terminals in \(R\). For every pair in each label require a simple path of length \(D\) with all interior vertices outside \(R\). Possible paths for different labels must have disjoint interiors regardless of which pair is selected in each. Paths from the same label may overlap. Then
\[
 \sum_{\text{labels }L}(|L|-1)\le2|R|.\tag{1}
\]
Indeed, use one binary variable for each terminal-label incidence. Prescribe even parity at every label and at each terminal impose
\[
 \sum_i x_i+\sum_{i<j} x_ix_j=0
\]
over the incident variables in \(\mathbf F_2\). This excludes terminal weights one and two. If (1) fails, the product of one plus each left side has degree at most the number of labels plus \(2|R|\), strictly below the number of variables. Every monomial omits a variable and sums to zero over the binary cube. The product is the indicator of common solutions, so besides zero there is a nonzero solution. Each active label selects exactly one pair. Parallel selected pairs would form a simple physical cycle of length \(2D\). Thus the selected edges on the active terminals give a nonempty simple graph of minimum degree at least three. A simple dyadic cycle lifts to a simple dyadic cycle by multiplying by \(D\). This contradicts order minimality.

If an envisaged route of length four or eight has coincident ends but otherwise distinct vertices, it is already a forbidden cycle. In particular any three prescribed high contacts for which all three pairwise routes exist must have different terminal labels. All length-two routes used here have distinct ends by construction.

## High vertices, witnesses and an initial packing

The set \(H\) of vertices of degree at least four is independent by edge minimality. Write \(h=|H|\). The other vertices are cubic, and none has three high neighbors by vertex minimality. Partition the cubic vertices into \(L_i\) according to their \(i\in\{0,1,2\}\) high neighbors. Put \(a=|L_0|,\ b=|L_2|,\ x=2h-b\). The \(L_2\) sites give a length-two projection on \(H\), so \(x\ge0\). Counting degrees yields \(q=h+(a+x)/2\). We can assume \(h>0\), since the conclusion follows immediately for a cubic graph.

Let \(D_0=G[L_1\cup L_2]\). Each component is a path (isolated sites allowed) or cycle. Use \(s=3k+r,\ 0\le r\le2\) for its order and \(b_i\) for its number of \(L_2\) sites. Write \(K=\sum k,\ R_0=\sum r,\ S=\sum s=n-h-a\). Let \(L\) count the components of positive remainder touching \(L_0\), and \(J\) the others of positive remainder. Components counted in \(J\) are whole components of \(G-H\). Each has a high witness with at most two neighbors outside the component, since otherwise deleting that component would preserve minimum degree three. Assign one witness to each such component. It has at least two contacts inside. Any witness used twice has degree four and two contacts in each of its two assigned components. No witness is used three times. Let \(W\) be the double witnesses and \(w=|W|\).

Use Alice's packing of \(k\) disjoint consecutive triples in each component. We need three elementary facts about path packings.

* In \(3k+1\) sites any one prescribed site can be kept from being a triple endpoint. Count from one. For residue one modulo three leave the chosen site uncovered. For residue two put the hole last and for residue zero put it first, making the site a middle. The same conclusion holds in \(3k+2\) sites by leaving the last out first.
* In \(3k+2\) sites **any two nonadjacent sites** can simultaneously avoid being endpoints. For \(i<j\), if some \(p\equiv1\bmod3\) satisfies \(i\le p<j\), split after \(p\) and use the preceding fact separately on the two parts. Otherwise nonadjacency forces \(i\equiv2\bmod3,\ j=i+2\). Pack through \(j-1\) from the first site, leave \(j\) uncovered and pack the remaining suffix. This makes \(i\) a middle.
* On any path of positive remainder, one may instead reserve either specified end as an uncovered site. On a cycle of positive remainder any one site can be left uncovered by rotation.

In each component assigned to a double witness, when there is an \(L_1\) contact to that witness keep one such contact from being a triple endpoint. In every component counted by \(L\), reserve an uncovered end adjacent to \(L_0\) and assign it to one neighboring site of \(L_0\). At each site receiving \(j\ge2\) assignments form a label of size \(j\) on the high contacts of these assigned sites, using the four-edge path through the common \(L_0\) site for each pair. This is permissible since \(j\le3\), and different labels have disjoint interiors. Define \(k'=\sum (j-1)_+\) over \(L_0\). Thus
\[
 L\le a+k'.
\]
Each base triple gives a two-terminal four-edge label after adjoining one high neighbor at either end. Whenever the endpoint is in \(L_2\), choose its neighbor outside \(W\); such a choice exists because a double witness uses all its incidences on its own two assigned components. No added label meets \(W\).

At each double witness the number of incident length-two labels plus twice the number of incident length-four labels is at most four. In one assigned component with two \(L_2\) contacts the cost is two, with one \(L_2\) and one \(L_1\) it is one, and with two \(L_1\) contacts it is at most two. Delete these witnesses and incident labels in both projections, applying (1) independently on \(H\setminus W\). Only two-terminal labels were deleted. Therefore
\[
 b+2(K+k')+2w\le6h.\tag{2}
\]

## Marking sites

Retain one assigned component per distinct witness. Each retained component has its own distinct **owner**, and the \(t=h-m\) remaining high vertices are **free**, with \(m=J-w\). This assignment is fixed for the rest of the proof.

In a component define \(A\) to be the sites with a free high contact, \(V\) the sites with a contact to that component's owner (empty on unowned components). A site in \(A\cup V\) is marked. Let
\[
 d=|A\cap V|,\quad X=s-|A\cup V|,\quad
 U=T_i+f_{2,i},
\]
where \(T_i\) counts incidences to owners of *other* components and \(f_{2,i}\) counts sites with two free contacts. Because there are \(s+b_i\) high incidences, these quantities satisfy
\[
 U=X+b_i-d,\qquad \sum U\le2m+2t=2h.\tag{3}
\]
The bound uses at most two exterior incidences per owner and (1) on the free terminals at length two. A member of \(A\cap V\) will be called a dual site. On an owned path the two ends are precisely its \(L_2\) sites, so only these ends can be dual. No cycle contains an \(L_2\) site.

Let \(M(B)\) be the largest number of disjoint consecutive triples with both outer sites in \(B\). Their middle sites are arbitrary. Use \(M=M(A\cup V)\). Applying a base packing and discarding triples with unmarked endpoints gives
\[
 M\ge k-X.\tag{4}
\]
An eligible triple can serve as a leg from the owner to a free vertex if its endpoints can be taken one in \(V\) and the other in \(A\). Two endpoints in \(V\) are impossible by four-cycle avoidance. Hence a marked triple either has both ends in \(A\), can serve as a leg, or both. In particular a marked triple using a dual site can do both.

## Simultaneous projections

For each component let \(f\) be the maximum of the available entries below.

1. \(M(A)\).
2. If owned, \(M-2\).
3. If \(d=2\), \(1+M(A\setminus V)\).
4. If \(s=5,\ d=2\) and the middle site belongs to \(A\), the value two.

Then
\[
 \sum f\le2t.\tag{5}
\]
Each component chooses one maximizing option. In option one take the corresponding four-edge paths on free terminals. In option two use the owner as an additional terminal and take all \(M\) paths, which pays for two more paths than counted. In option three take the four-edge path via both dual endpoints and the owner as an internal vertex. Take also the triples whose endpoints avoid the dual sites. The latter are path endpoints and cannot be middle sites. In option four, take a three-terminal label on the free contacts at sites \(1,3,5\), using the two rail triples and the path via the owner between the extremes. These are all length-four routes. Distinct owners and distinct components ensure disjoint interiors across all labels. A vertex used as an interior owner is never an option-two terminal. With \(c\) option-two choices, (1) bounds \(\sum f+2c\) by \(2(t+c)\).

For each component let \(p_i\) count the maximum number of vertex-disjoint triples that can serve as legs. Put
\[
 g=\min(2,(p_i-1)_+).
\]
When \(p_i\ge2\), choose \(\min(3,p_i)\) legs to make a label on free vertices. The four-edge legs join at the owner so that every selected pair gives an eight-edge route with seven distinct interior vertices, including the owner. Equal free ends would form an octagon. Different labels use distinct owners and disjoint components. Applying (1) independently at length eight yields
\[
 \sum g\le2t.\tag{6}
\]
If \(g=0\) then \(M\le f+1\), since at most one triple in any marked packing can serve as a leg. If also \(d=2\), option three even gives \(M\le f\). All triples other than the possible leg have both endpoints in \(A\) and avoid the dual sites. In general \(M\le f+2\).

## Per-component inequality

Let \(j_i,l_i\) be the indicators of the two positive-remainder classes counted by \(J,L\). We claim
\[
 k+b_i+2r\ \le\ U+f+\tfrac32 g+5j_i+4l_i.\tag{7}
\]
For an unowned component, \(d=0\), \(f=M\), so (3) and (4) give \(k+b_i\le U+f\). The remainder is covered by \(5j_i+4l_i\).

For an owned component \(j_i=1\). If \(r=1\) or the component is a cycle, (7) follows from
\[
 k-1\le U+f+\tfrac32g.
\]
Indeed \(M\ge k-X\), \(X\le U\), and \(M\le f+1\) when \(g=0\), \(M\le f+2\) otherwise.

It remains to handle an owned path of order \(3k+2\). Here \(b_i=2\) and the target is
\[
 k+1\le U+f+\tfrac32g,\qquad U=X+2-d.\tag{8}
\]
For \(g=2\) this follows from \(M\le f+2\) and (4).

**Case \(g=0\).** For \(d=0\), (4) and \(M\le f+1\) are sufficient. For \(d=1,2\) with \(X>0\), avoid one unmarked site as a triple endpoint, so \(M\ge k-X+1\). Use \(M\le f+1\) for \(d=1\) and \(M\le f\) for \(d=2\).

Suppose now all sites are marked. With \(d=1\) we need \(f\ge k\). This holds trivially at \(k=0\). Otherwise start a packing of \(k\) triples at the dual end. The first triple can serve as a leg and also as a free-to-free path, since its third site cannot contact the owner. No other triple can be a leg. All \(k\) triples thus have both endpoints in \(A\). With \(d=2\) we need \(f\ge k+1\). At \(s=2\) this follows from option three. At \(s=5\) the third site must be in \(A\), giving option four. At \(s\ge8\) the two end triples are disjoint legs, contradicting \(g=0\).

**Case \(g=1\).** The integer inequality \(U+f\ge k\) suffices. For \(d=0\) use (4) and \(M\le f+2\). For \(d=1,\ X>0\) again obtain \(M\ge k-X+1\). For \(d=1,\ X=0\) start the packing at the dual end as before, assuming \(k\ge1\). That first triple can serve as a leg and has both endpoints in \(A\). At most one other triple could be a leg, giving \(f\ge k-1\) as needed.

Let \(d=2\). We need \(f\ge k-X\). At \(s\le5\), option three is enough. For \(s\ge8\), if there are two nonadjacent unmarked sites, choose a packing avoiding both as endpoints, as proved above. Discarding at most \(X-2\) triples gives \(M\ge k-X+2\), which suffices.

If \(X=0\), include both end triples and fill in between to obtain \(k\) triples. The end triples are both potential legs and both have their endpoints in \(A\). No other triple can be a leg, so \(f\ge k\). In the only remaining case there is one unmarked site or an adjacent pair. At least one of sites \(3,s-2\) is marked since they are not adjacent. Use that end triple, which again is a potential leg and has both endpoints in \(A\). In the remaining path, of order \(3(k-1)+2\), pack \(k-1\) triples avoiding a prescribed unmarked site as an endpoint if any remain. Discard at most \(X-1\) triples with unmarked endpoints. The resulting packing has at least \(k-X+1\) marked triples. At most one besides the first can be a leg, giving \(f\ge k-X\). This proves (8) and (7).

## Summation

Summing (7), using (3), (5), (6) and \(m+t=h,\ J=m+w\), gives
\[
 K+b+2R_0\le 2h+5t+5J+4L=7h+5w+4L.
\]
Since \(S=3K+R_0\), (2) and \(L\le a+k'\) yield
\[
 \begin{aligned}
 2S&\le7h+5(K+w)-b+4L\\
 &\le22h-\tfrac72 b+4a-k',\\
 4n&\le48h-7b+12a-2k'=34h+7x+12a-2k'.
 \end{aligned}
\]
Thus \(34q-4n\ge 5a+10x+2k'\). The uniform incidence labels and the incompatible packing choices belong to separate applications of the projection principle.
