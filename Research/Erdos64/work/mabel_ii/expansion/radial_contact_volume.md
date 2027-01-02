# Counting contacts at the remaining price in a branch

2 January 2027 UTC. This is a version of [the simultaneous volume charge](radial_relative_volume.md) with a shorter budget for paths **to the counted sites**. A target may reach a label along a private tail of arbitrary length. A path earning the counted extension does not have to traverse that tail.

## 1. Statement

Let X be a finite simple dyadic-free graph of order at most \(2N\), with the one-defect comparison strictly below N. Take a nonempty S containing every site below degree three and let \(L\ge3\) bound the length of any simple path in \(X-S\). Write \(s=|S|\). In each of any collection of different components of \(X-S\) take a root and a set of targets there. Require that

* every simple path in that component from the root to one of its targets has length through D, for the same \(D\ge1\), allowing a trivial path,
* each target has a path to S, ending at first hit, and these tails are disjoint except at their final sites.

The roots need not themselves have any prescribed access into S. All other overlaps of the tails with the paths being bounded are allowed. With
\[
                 K=2+D+\ln(2L),\qquad
                 A(D,L)=\exp\!\big(C[\ln K+\sqrt{D\ln K}]\big)
\]
for an absolute C, the **total number of targets** is at most
\[
                                  s A(D,L).                    \tag{1}
\]
The length L is used only inside a logarithm in K. In particular at bounded D the factor over s is polynomial in \(\ln(2L)\). The count never charges the degree of a deleted vertex as a number of initial losses.

## 2. Restrict the payment to paths reaching targets

Use the original S and increasing cuts \(S'\supseteq S\) of size a. Retain only current components containing a desired target. Each has its entrance x and a saved simple path from its original root to x, otherwise contained in \(S'\), entirely avoiding S. Initially take the root as x. We always stay inside the original component. In a present component **every** simple path from x to a surviving target costs at most D minus the length already saved, by concatenation.

Root the block tree at x with bridges as blocks. For a block B let u be its entrance and \(U_B\) its nonentrance sites with all descendants. This is a component after deleting u there. Call B relevant if \(U_B\) contains a target. Call it heavy if at least three edges from \(U_B\) go to \(S'\). Any chain of relevant blocks has at most D blocks since one can follow the chain to a target entering its last open side. Every relevant block has circumference through \(2D\). Indeed through any nonbridge B a passage from u to the joint leading toward a target, or to the target itself, can earn at least half the length of a largest cycle by disjoint approaches and the longer arc. The two contacts differ and the remainder of the path is before B or in the corresponding hanging branch.

Over **all components at this cut**, the number of relevant heavy blocks is
\[
                          O(a D\ln^2(2L)).                      \tag{2}
\]
Apply [the repeated-entrance proof](radial_relative_volume.md#2-blocks-across-many-components) to minimal **relevant** heavy blocks, defined by having no proper descendant with both properties. Their open sides are still disjoint. Put aside at most eight of open order at least \(N/4\), and when \(a\ge N/4\) just count by order. Taking one per entrance and identifying the actual \(S'\) contacts separately charges \(O(a\ln(2L))\) different entrances by the true power projection. The power length is through \(L+2\) since all ordinary sites on it avoid the original S. Add those different entrances to the label set for a second individual fold, paying \(O(a\ln^2(2L))\) minimal sides. If this label set reaches \(N/2\) use the total order bound directly. The original closed side comparisons at the two folds are below N as in that proof. The depth cost is now D. No estimate on the irrelevant block chains entered the calculation.

Every maximal light side contains at most **three** targets. A tail from a target in the open side must either use one of the at most two edges from it to \(S'\), or go through its attaching site u to get out. Only one can use u since it is not in S. This also holds when the tail first meets a current cut site that was not originally a label. Unlike (2), this count needs no bound on orders of light sides.

Take \(r=\lceil\sqrt{D\ln K}\rceil+2\) when \(\ln K<D\), and \(r=2\lceil D\rceil+2\) otherwise. Select all first relevant heavy blocks of circumference at least r in the rooted trees. Earlier relevant heavy blocks, including branches on which there is no selection, have combined order through \(a K^{O(1)} C_0^r\) for some absolute \(C_0\) by the simultaneous small-block estimate (3) of the cited proof. There are \(O(a)\) roots. Every target outside the selected open sides lies at one of these sites or in a maximal light side attached there. Temporarily deleting all those sites and entrances makes each of those sides a separate component, giving at most \(a K^{O(1)} C_0^r\) of them by the component bound. Hence the number of such targets has the same estimate. No payment of L in this estimate is needed for a light side.

For each selected block take the approach from x to its entrance u and the cycle with the two first-hit approaches as in [the common cut](radial_relative_volume.md#3-the-first-blocks-reaching-their-thresholds). Use the cycle itself if u already lies on it. The approach to u has length at most D by extension toward a target. **Inside** the block every path has length at most \(4D^2\). Indeed join its two ends by a shortest path of length at most the block circumference by 2-connectivity. Cut at visits to that shortest path. Each portion has length through the circumference by the simple cycle it closes or is one common edge. By the \(2D\) bound the asserted estimate follows. Thus all these selected cut lists together cost at most \(a K^{O(1)}\), including any deleted targets.

Keep the surviving components in the selected sides that contain any target. Each receives an extension of its saved path by at least \(r/2\) edges. Indeed any remaining part of the block attaches at two current cycle-and-approach sites including one different from u, and a hanging component at a removed nonentrance site can be entered there. Use the longer cycle arc as in the common cut. Paths to other selected blocks never entered this open side. The new entrance is just the first site in that remaining component. The extension stays inside the original component in \(X-S\) and the saved path can still be continued to a target, allowing immediate arrival.

Hence there are at most \(1+2D/r\) visits along any history, with all components processed simultaneously. Each step costs at most \(aK^{O(1)}C_0^r\) targets, enlarging a by a factor only \(K^{O(1)}\). The logarithm of the final target count divided by s is at most
\[
                     O\big((1+D/r)\ln K+r\big),
\]
proving (1) with the stated dependence. This counts different target vertices, not multiple registrations of the same vertex.

## 3. Repeated gates in actual blocks

Keep X,S,L as in §1. Take f tests, each inside a nonbridge block B of \(X-S\), with different blocks allowed anywhere in the block tree. In B a test consists of a subgraph J with two different root sites x,y and no exits inside B except through x,y. It suffices to have the following rules.

* Every vertex of J except its roots has all its B incidences in J. In each one block the tests have disjoint open parts, meaning J off its roots. None of their open sites is another's root. Edges of distinct tests are disjoint. The whole block with its own two roots may count as one test. These conditions hold for incomparable entered sides of [the reduced tree of skeletons](shared_ordinary_cycle.md#2-a-tree-of-two-terminal-pieces), taking their two real entering poles and the whole material on each indicated side.
* A record inside J gives a gate \(u\ne x\), a direct link xu or a nontrivial two-contact slot at x,u with a genuine through path. Slot interiors have no other B exits. In each block all recorded slots have disjoint interiors, avoid all recorded contacts openly and use distinct edges. Unordered pairs x,u may repeat when using distinct real slots. This permits all side links at one repeated x along a single descending chain of occurrences, recording only the links **off** the continuation and any chosen final links with the same x. Use complete immediate-link expansions, rather than just a path inside them.
* Every gate belongs to the component of y in \(J-x\) and **every** simple path there from y to u has length at most D. When \(u=y\) just count the trivial connection.

Then the total number of records over all tests and blocks, including repetitions, is at most
\[
                             (s+f) A(D,L)                        \tag{6}
\]
on increasing C in (1).

To see this, augment S by all test roots. In each occupied component of \(X-S\) take any base and put aside also the entrance toward that base of each block B carrying a test. Call the enlarged list \(S_0\), of size through \(s+3f\). No component after this deletion can contain remaining sites from two different tested blocks, by the block-tree separation at the entrances. A path with ends in one block can never go out of the block at an intermediate site, as any returning visit would repeat its only joint. Consequently no two different open tests can contribute gates off \(S_0\) to the same surviving component either.

For every different gate outside \(S_0\) take one tail in that recorded slot toward x, stopping at first hit of \(S_0\). They are disjoint until their last hits. Within a block this follows by the private-open and contact rules. Across blocks any common site before stopping would be a shared surviving site, excluded by the preceding separation. In each remaining component with such gates take a genuine fixed approach from y in \(J-x\) to that component, stopping on first entry. Use this site as root. Any simple path from it to any target in that component stays in J, avoiding x. Indeed its ends are in B, leaving the block does not help, and both test exits are blocked. Prepending the approach therefore gives a simple y-to-gate path in the **original** \(J-x\). Its price is through D. The initial approach may pass newly deleted sites, since it is used only to bound the length. Thus (1) gives \((s+3f) A(D,L)\) on the different remaining gates. Gates in \(S_0\) already number at most \(s+3f\).

For multiplicities put every actual gate in the cut too, making \(S_1\). Direct recorded edges cost \(O(|S_1|)\) by the hereditary linear edge bound through order \(2N\). This follows from strict 2-degeneracy below N and averaging induced samples of order less than N when needed. Among nontrivial records set aside slots meeting \(S_1\) openly, at cost \(O(|S_1|+f)\). Indeed in a given block each such hit costs at most one slot. The total incidences of \(S_1\) in all the tested blocks are bounded by \(|S_1|+f\) by the block-site incidence forest. Every other recorded slot now has an open site in a component off \(S_1\) different from that of any other such record. The two poles have been removed and a route leaving and returning to its block would repeat a joint. Distinct blocks were separated already. The component count pays \(O(|S_1|)\), proving (6).

In particular suppose every true x,y passage of the test has price through p, and each recorded slot has maximum at least \(p-D\). If y lies outside its open part, any simple y,u path in \(J-x\) misses that open part. It would have to enter through u and return to u. Thus the maximum independently appends to the prescribed end and every such y,u path costs through D. This test also works at successive occurrences sharing the pole x. In a whole chain rooted in \(J\), use the **original** through budget p and the threshold \(p-D\) on each tested link. Each u must still be reachable off x, for example by the logical route through its specified link with its rest toward y. No path here is given the weight of a virtual edge, and a gap measured against a different parent price requires its own verification.

## 4. Logical form with private slots

There is a logical version of **all** §§1–3. Take X to be a finite simple graph with real private slot expansions such that the full physical graph has order at most \(2N\), is simple and dyadic-free, and every internal slot site and every anchor outside S has its full physical star of degree at least three. Every slot consists of its through passages and has maximum physical price at most H. Measure distances, paths, the D and L bounds and the subsidiary tests in the **logical graph**, with the same restriction to \(X-S\). Use
\[
                K=2+D+\ln(2+(L+2)H)
\]
in both (1) and (6). When \(H\le(2L)^{C_0}\) this changes the estimates by an absolute factor in the exponent depending only on \(C_0\). In §3 a recorded link or larger region now refers to its logical subgraph of a block. Accordingly both p and its remaining-cost test at the end of §3 must then be logical.

For the checks, after each anchor cut containing S, different components lift separately on all the true expansions meeting them. Their open lifts have disjoint sites and all physical stars restored. Hence one can use physical 2-degeneracy as in [the bounded grouping proof](radial_path_volume.md#2-counting-components-and-large-blocks). Set aside open lifts of order at least \(N/4\); for a cut of order at least \(N/4\) use the total order instead. At each remaining group of open order below \(N/2\), the first physical site off the cut of each component's open lift must receive an earlier incidence from the cut. A cut site pays for at most two. This proves the linear component estimate irrespective of the number of incidences in one slot. The simultaneous treedepth charge therefore applies in the logical blocks.

A heavy side has at least three genuine physical incidences to the current exterior, since three logical links enter there. At minimal relevant heavy sides the open physical material, restoring even links to the entrance, is mutually disjoint. The same order exceptions and projection argument work. Read a power passage between anchor labels at its successive visits to anchors. It uses at most \(L+2\) real links since the intermediate sites avoid the original S. Its physical power is at most \((L+2)H\). This is exactly the changed logarithm. A label identification adds no edge cost to such a passage. For the direct logical edges in §3 use the linear edge bound on any set of anchors. When this set has size below \(N/4\) divide the corresponding links into the same bounded number of groups by open physical order, setting aside at most eight large ones. Each group is logically 2-degenerate since a minimum-degree-three subgraph after lifting its slots would still have minimum degree three at strict order. For larger anchor sets the physical linear edge bound suffices. All other tests use only the actual logical graph, with no physical interpretation required for a new closure.

[Checks](radial_contact_volume_check.py) and [receipt](radial_contact_volume_check.txt) test the use of target-restricted depth, the three-slot charge at a light side, the first-entrance argument and repeated gates across different blocks.

## 5. Avoiding the logarithmic allowance at tiny drops

In both formulas one may bound the exponential factor instead by \(C_0^{D+1}\), which can be preferable at very small D compared to \(\ln\ln(2L)\). For (1) here the private tail hypothesis can be omitted. Use the same rooted-component invariant as in §2. At each round add the current root of each occupied component to the cut. Each remaining component containing a target has a site adjacent to the old root and takes that site as its own root. This extends its saved path by one edge. Thus there are at most \(1+\lfloor D\rfloor\) rounds. The component count increases the total cut size by at most a fixed factor at any round, and every target is eventually paid. The same proof and the final multiplicity payment of §3 work for (6) and on the logical graph of §4. This is the direct growth test of [full stars](../slot_counts.md#3-full-stars-by-growing-a-connected-set) applied simultaneously at the actual losses.
