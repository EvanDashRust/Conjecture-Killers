# Three exits from a component outside a longest cycle

1 January 2027 UTC. A graph argument for [the transfer to orders](transfer.md). In this note all lengths count graph edges. No forbidden lengths, degree bound or price assumption is needed for the main theorem.

## 1. A third of the circumference

Let G be a finite simple 3-connected graph, C **any** longest cycle, \(b=|C|\). With treedepth counting vertices on a branch and \(\operatorname{td}(\varnothing)=0\),
\[
           \boxed{\quad \operatorname{td}(G-V(C))\le
                                  \lfloor b/3\rfloor-1 .\quad}             \tag{1}
\]
The bound is attained at arbitrarily large b. In fact it holds component by component provided every nonempty subset of the component has at least three different neighbors outside that subset.

We use [Segal and Verstraete, Lemmas 3.1 and 3.2](https://arxiv.org/pdf/2609.16083#page=4), drawing on [Briański et al., Lemmas 3 and 4](https://arxiv.org/pdf/2211.11410#page=3). The two-connected bound in that work is \(\lfloor b/2\rfloor-1\). The path fact we need is this. For any two distinct vertices x,y of a 2-connected F there is a simple x,y path of length at least
\[
                          1+\operatorname{td}(F-\{x,y\}).                \tag{2}
\]
This holds also for the single edge. Deleting a vertex lowers treedepth by at most one. Taking a disjoint union takes the maximum. If each component off B attaches at only one site in B, adding B back costs at most \(\operatorname{td}(B)\). Hang each component's elimination tree directly below its only attachment site in an elimination forest for B. We only use this estimate for single-site attachments.

For two distinct sites u,v of C let \(s(u,v)\) be the shorter C distance. Every proper u,v ear has length at most \(s(u,v)\) since we can keep the longer arc. Three different sites satisfy
\[
                        s(a,b')+s(b',c)+s(c,a)\le b .                    \tag{3}
\]
We will use three pairwise bounds with the **same three sites**. The ears proving the separate bounds need never appear together. Each comparison uses its own single simple cycle.

## 2. A central block and two arms

Fix a component H off C, with \(h=\operatorname{td}(H)\). A singleton has at least three neighbors on C. Each pair of those neighbors has shorter distance at least two, so \(b\ge6\). Assume H has an edge.

At each cutvertex x of H choose a component of \(H-x\) of treedepth at least \(h-1\), and point x toward it in the block-cutvertex tree. In detail, orient the incidence to its chosen block out of x and all other incidences into x. A sink B exists and is a block. Thus for **each** \(x\in B\) the component of \(H-x\) containing \(B-x\) has treedepth at least \(h-1\), also when x is not a cutvertex.

Write \(D=\operatorname{td}(B)\), \(D_x=\operatorname{td}(B-x)\), \(q=h-D\ge0\). At x let \(\rho_x\) be the largest treedepth of a component of \(H-B\) attached there, zero for none. Each such component U attaches at just x in H. Attaching their elimination trees below the single incident vertex of the block gives
\[
                 \max_{x\in B}\rho_x\ge q,\qquad
           \max_{y\in B-\{x\}}\rho_y\ge h-1-D_x \quad (x\in B).           \tag{4}
\]
Here \(D_x\in\{D-1,D\}\). In particular if just one x has \(\rho_x\ge q>0\), then \(D_x=D\) and a second site has \(\rho_y\ge q-1\).

An ordinary exit from x is a path to a C site a, either direct or through a single component U attached at x, internally avoiding the block and C. It has length at least one. If \(\rho_x>0\), there are at least **two different** possible C sites for exits of length at least \(1+\rho_x\). To see this, fix a maximizing U and forbid any one site z of C. On U and x put an auxiliary vertex y adjacent to sites of U seeing \(C-z\), and add xy. This is 2-connected. Deleting x or y leaves a connected graph since U has neighbors at x and on \(C-z\). Deleting an internal vertex v leaves all components joined to x or y since otherwise a separated set has only v and z as possible external neighbors in G. Apply (2) to x,y and expand the final edge to one true site of \(C-z\). The path has length at least \(1+\rho_x\) and cannot have used xy. This works at every forbidden z.

Exits from different block sites use disjoint components off B. For exits to different C sites concatenate them with a simple path inside B. By (2) the internal length is at least \(D-1\), and at least D if one endpoint x has \(D_x=D\). With exit lengths \(1+i,1+j\) this gives
\[
              s(a,b')\ge D+1+i+j+
              {\bf1}_{\{\text{one used block site has }D_x=D\}}.         \tag{5}
\]

## 3. The block with at least three sites

The ordinary exits admit a matching of three different block sites to three different C sites by vertex Menger, taking the last block and first C visits. Alternatively a cover of size two would separate the surviving B from the surviving C. Here we use the stated three-neighbor property inside H. If \(q=0\), apply (5) on each pair in the matching, and (3) gives \(b\ge3(D+1)=3(h+1)\).

Suppose first there are two sites x,y with \(\rho_x,\rho_y\ge q>0\). At each keep the set A or F of C labels reachable at extra length at least q. Both sets have size at least two. Choose any ordinary exit from a third site to c. Unless \(A=F=\{a,c\}\) for some a, we can take distinct labels from A and F avoiding c. Apply (5) three times, obtaining
\[
                        b\ge3(D+1)+4q .
\]
In the exceptional case \(A=F\) of size two, try **all** ordinary exits from other block sites. If they all end in this common pair, another label z is reachable by an ordinary exit from x or y by the matching. Use the two long exits for the distance between the common labels, giving bonus \(2q\) in (5). For the distances from z to each of them take that ordinary exit and the long exit at the *other* block site, giving two bonuses q. This proves the same total.

Suppose instead just x has \(\rho_x\ge q>0\). Now \(D_x=D\). For \(q\ge2\) take y with \(\rho_y\ge q-1\) by (4). Run the preceding argument with bonuses q at x and \(q-1\) at y. In the three-site matching case x earns an additional unit in each of its two pairs, giving the same \(4q\). In the common-pair exception the distance between the pair earns \(q+(q-1)+1=2q\). Each distance to z uses both x and y again and earns at least \((q-1)+1=q\).

For \(q=1\) take an ordinary three-site matching. Try to use one long exit at x and two ordinary exits from distinct **other** sites with distinct labels avoiding its endpoint. If x is absent from the matching this is always possible. If x is present, retain the other two exits. Success earns two extra units on each of the two pairs involving x. The only remaining possibility has both other labels as the entire set of long labels at x. For the distance between these two labels use a long exit at x and the opposite ordinary one, earning two units. For each of their distances to the original third label use the original ordinary exit at x and the matching exit, earning one extra unit per pair. Thus in all cases
\[
                     b\ge 3(D+1)+4q=3(h+1)+q .                          \tag{6}
\]

## 4. The bridge block

Let B consist of x,y and their edge. Here \(h\ge2\) and (4) gives \(\rho_x,\rho_y\ge h-2\). At each site there are at least two C labels accessible with exit length at least \(h-1\). When there are no components attached there, use the two direct C neighbors forced by the three-neighbor condition on that singleton. Write A,F for these two label sets, allowing more than two labels. Different labels across sets have shorter distance at least \(2h-1\). Within either set two labels have distance at least two, since their neighbors in H can be joined through the connected H.

* If the sets are disjoint choose two labels of each. Of the four cyclic gaps at least two are between sets. Thus \(b\ge2(2h-1)+4\).
* If they intersect with union of size at least three, take a common label and two other labels, one in each set and distinct. Their distances are all at least \(2h-1\), giving \(b\ge3(2h-1)\).
* If they coincide with union of size two, H sees a third C label z via an ordinary exit from one of x,y. The distances to z from each common label are at least \(1+1+(h-1)=h+1\) by going across the bridge. Hence \(b\ge (2h-1)+2(h+1)\).

Every lower bound is at least \(3(h+1)\). This finishes (1).

## 5. Sharpness and the ordinary toughness bound

Use three external sites and four disjoint copies of \(K_h\), \(h\ge1\). Join each external site to every clique vertex. There are no other edges between the pieces. The result is 3-connected. A simple cycle uses at most three pieces unless confined to one. A longest cycle uses three full pieces through the three external sites and has length \(3(h+1)\). The remaining clique has treedepth h. These are graph tests, with no claim that such cliques are allowed ordinary openings.

In particular if G is also t-tough, \(t>0\), then
\[
                   |G|\le b(1+1/t)^{\lfloor b/3\rfloor-1}.              \tag{7}
\]
Indeed begin with C and include the levels of an elimination forest of \(G-C\) in turn, as in [Segal and Verstraete, Theorem 1.2](https://arxiv.org/pdf/2609.16083#page=5). Different next-level roots represent different remaining components or parts with no edge between them, so there are at most as many as components. At accumulated size s this costs at most \(s/t\) vertices. For a single remaining component it suffices that \(b\ge t\) in a noncomplete graph, since a minimum-degree vertex has a nonneighbor, hence degree at least \(2t\), and the endpoint of a longest path closes a cycle of length at least the minimum degree plus one. The complete case is immediate. In the logical application a slightly better component inequality is available and the marker needs separate treatment.
