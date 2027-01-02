# Long paths paid by leaving a large child behind

2 January 2027 UTC. This records an independent intermediate estimate strengthening the order versus free path length estimate of [Mabel radial_path_volume](https://github.com/EvanDashRust/Conjecture-Killers/blob/65f2c3b91d4f1e1af8be24548f37d69f0025ce01/Research/Erdos64/work/mabel_ii/expansion/radial_path_volume.md) at unbounded degree. We use its incidence calculation. The extra ingredient is a path passing through whole unused large children along **one** descending line in the ordinary decomposition. We do not use the asymptotic four-round proof, AngularTransfer, any uniform path exponent, or a hypothesis on interval growth.

The concurrent [Mabel radial_branch_volume at dbebc1a1](https://github.com/EvanDashRust/Conjecture-Killers/blob/dbebc1a1239b882ff9f75d10d693f54ba3cdeb1c/Research/Erdos64/work/mabel_ii/expansion/radial_branch_volume.md) gives the same paid traversal as §3 and a sharper final estimate than (1) using her light-side bound. [LocalBlockCount](LocalBlockCount.md) extends the traversal to occupied poles in a damaged block. [SquareLog](SquareLog.md) uses this extension and her small-side method to improve (2) further. No priority claim is intended for the shared argument.

## 1. Statement

Let X be a finite nonempty simple dyadic-free graph of order \(n\le2N\), where N is the numerical one-defect comparison cutoff (possibly infinity). Let z count its vertices of degree below three. Write L for the largest length in edges of **any simple path**, floored at three, and \(k=2+z+L\). Then
\[
       \boxed{\quad \ln(2+n)
             \ll \ln(2L)\big(\ln k+\sqrt{L\ln k}\big).\quad}      \tag{1}
\]
At bounded z or even \(z\le\ln^A(2+n)\), for each fixed A, this gives
\[
           \boxed{\quad L\gg_A
                 \frac{\ln^2(2+n)}{(\ln\ln(8+n))^3}.\quad}        \tag{2}
\]
In particular (2) applies at both physical minima, including a minimum with a cutvertex. No assumption on the ratio of the maximum degree to L is made. The estimate remains short of a polynomial lower bound. For very large z use also the separate elementary bounds in the cited note.

Use the elementary degree and component comparisons recalled in §2, the physical decomposition of [Astra general_pole_geometry](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/general_pole_geometry.md), and the unrooted construction in [Mabel shared_ordinary_cycle §§2,4](https://github.com/EvanDashRust/Conjecture-Killers/blob/65f2c3b91d4f1e1af8be24548f37d69f0025ce01/Research/Erdos64/work/mabel_ii/expansion/shared_ordinary_cycle.md). Only their structural parts are used. In particular there is no apparent finite-test or Pass 804 dependence.

## 2. Price and order of a logical node

We give the incidence estimate in the needed form. For \(S\supseteq Z\), with Z the original low sites and \(s=|S|\ge1\), the component count of \(X-S\) is \(O(s)\). Indeed if \(s\ge N/4\) use the order bound. Otherwise set aside the at most eight components of order at least \(N/4\) and group all others into constantly many lists of summed order below \(N/2\), closing a list as soon as its sum reaches \(N/4\). With infinite N use one list. Restore just the edges meeting these components including all true incidences into S. This is a strict smaller graph and 2-degenerate. In an ordering with at most two later neighbors the first site in each component has an earlier neighbor in S by fullness. Each S site pays for at most two in the list.

The same proof works within an opened 3-connected logical skeleton, with the two marker ends and all cut sites in S. The logical subgraph without the marker is 2-degenerate by restoring complete real slots of a putative higher-degree subgraph. Every non-endpoint still has logical degree at least three before the extra cuts. In this use the entire expansion has order below N.

Here is the incidence calculation of radial_path_volume §§2,4 and [Astra unrestricted_log_volume §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/unrestricted_log_volume.md). It gives
\[
 \begin{split}
      \ln(2+\Delta X)&\ll\ln k+\sqrt{L\ln k},\\
      \ln(2+\Delta R)&\ll\sqrt{p\ln(2p)}
 \end{split}                                                       \tag{3}
\]
for a simple rigid skeleton R of an ordinary raw of true port maximum p and strict order. To see the parameters in the second line, each link maximum is at most p by a common circuit with the marker. A logical cycle through the marker has length at most \(p+1\) and any other has length at most \(2p\) by its physical lift and two disjoint approaches from the ports. Thus every simple logical path has length at most \(5p\) by [Locke's ten-cycle cover](https://www.sciencedirect.com/science/article/pii/0095895682900363). All subsequent counts of blocks, paths and degrees in this use are logical. In particular we do not use an upper bound \(5p\) on arbitrary physical paths through the interiors.

For a direct verification of (3), in either application start S with the low sites or marker ends and add one maximum-degree vertex. Use \(L'=L\) or \(5p\), respectively, as path budget, and \(k'=k\) or \(10(p+1)\). In a component H outside S choose an entrance x and count edges from this component to S as mass. Root its block tree at x. For each block, take the side consisting of its vertices apart from the entrance toward x and all descendants there. This side is connected, with exterior only in S and the one entrance. Say it is heavy if at least three edges go to S.

There are \(O((s+1)^2 L'\ln(2L'))\) heavy blocks. The minimal heavy sides have disjoint opens. Group to avoid repeated entrances at cost \(O(s+1)\) by the component bound with that entrance deleted too. An earlier entrance is not open in another minimal side. Restore all slots at the side, or all actual edges in the physical application, and identify the S names, retaining the entrance. For a physical test set aside at most eight sides of order at least \(N/4\), and use the trivial order bound if \(s\ge N/4\). In both applications the individual test has strict order. A duplicate or a forced dyadic opens a genuine power path between distinct names of S, allowing price two. Indeed otherwise only the entrance could be low and one can prune it if a leaf. The price is at most L in the physical calculation, and at most \((5p+1)p\) in the logical calculation by projection before identification. A path opening the merger cannot use one slot twice since each crossing traverses the private slot from one endpoint to the other. At each power the projected graph on S in this class is simple by doubling, dyadic-free by lifting, and has at most \(2s\) edges by comparison. There are \(O(\ln(2L'))\) powers. Every heavy block has a minimal one below it, and a chain has at most \(L'\) blocks. This proves the count.

Assign each mass edge in a maximal nonheavy side to its attachment site, all other mass edges to their own site. Load per site is \(O(s+1)\) by the component bound after deleting that site too and the at-most-two incidences from each nonheavy side. Thus all mass lies at x or the nonentrance sites of heavy blocks, counting each site in its earliest block. Pick a largest such group. If it lies in a block of circumference below a threshold r, the block has at most \(s C^r\) vertices. Indeed its treedepth is at most its circumference by [Briański et al.](https://arxiv.org/abs/2211.11410), with bridges immediate. In each round delete a minimum-depth point in each remaining component of the block. Each such component is in a different surviving component of H since an excursion off the block cannot return at a different site. Thus s plus all removed sites grows by at most a fixed factor per round.

Otherwise choose a cycle of length at least r and the access from x to the block's entrance u, then two disjoint approaches from u to the cycle if u is off it. Add the access and this whole system to S. At every site of the system other than u in the block there is a path from u inside it costing at least \(r/2\), using the other approach and a longer arc when necessary. Each surviving component of the block attaches to the system at a site other than u by 2-connectivity. Its assigned nonheavy sides stay with it. Apart from \(O((s+1)L')\) mass at the deleted sites, we can therefore pass to a largest remaining mass group at a polynomial cost in \(k'\), entering that component with a genuine extension of at least \(r/2\). Maintain the path to its entrance, all earlier path sites in the growing cut. This can happen at most \(2L'/r\) times, so \(s\le O((k')^2)\) throughout. A group at x stops immediately. Starting with the largest component mass, the logarithm of the initial incident count plus two is
\[
                       O((1+L'/r)\ln k'+r).
\]
This includes edges into the initial cut by adding its order, and permits selecting one maximum-degree site. Take \(r=\lceil\sqrt{L'\ln k'}\rceil+3\), including the case \(r>L'\). The marker adds at most one incidence in the logical use. This proves (3).

For any simple 3-connected graph on t sites with maximum degree d, [Jackson–Wormald as stated by Chen, Gao, Yu and Zang, p. 635](https://hub.hku.hk/bitstream/10722/44905/1/122126.pdf#page=1) give circumference at least \(1+\tfrac12t^{\log 2/\log(6d^2)}\). Therefore at an ordinary raw of price p its logical skeleton, including the parallel case by adjustment of the constant, has size
\[
                    \boxed{\quad\ln(2+|R|)
                         \ll\sqrt p\,\ln^{3/2}(2p).\quad}          \tag{4}
\]
At a simple unrooted skeleton in X, logical degree is at most \(\Delta X\) since different links use distinct first incidences at each vertex. Its cycles lift to real cycles and have length through L. Hence its log order is bounded by the right side of (1). A triangle or bundle satisfies this as well, including the number of occurrences in a bundle by the degree bound.

## 3. A paid fork on a single descending line

Let Y be any ordinary 2-connected body below N with two bivalent terminals, every other site full. Work in its actual recursive derivation into raw children with their real joins, as in general_pole_geometry. A child is one raw term, even if its logical slot has other such terms. Denote by \(p_U\) the maximum actual port length in an occurrence U and by \(M_Y\) the largest length of an arbitrary simple path in Y. Along every descending line the integer \(p_U\) drops strictly. At a rigid step the marked terminal route through that slot has at least one other positive link. At a parallel step there are two real leads. All child maxima are realizable one at a time in the parent, and jointly on a common route whenever their slots are jointly visited.

Mark a child of U as large if its price is **strictly above** \(p_U/2\). Then at most two are large. At any step of a descending line going to one of two large children, let Z be the **other** large child. For the list of all these steps we have the physical bound
\[
                       \boxed{\quad \sum p_Z\le M_Y .\quad}       \tag{5}
\]
The sum is over one line. The real passage proving (5) need not be a path between the two original terminals.

Indeed two large children cannot be in the same slot or on any common port traversal. In a parallel opening there are at most two alternatives. In a rigid one the two different links g,h and the marker e form a three-edge cut. Use [Lovász's three-edge criterion, restated by DeVos and Nurse, Theorem 1.2](https://www.journals.muni.cz/eurocomb/article/download/35582/31459/58972#page=2). Its common-vertex case also gives a cut, since a marker end has degree three in the completed rigid skeleton. Two cuts with e,g in common would give a two-edge cut by symmetric difference. Thus there cannot be three large children.

Begin at either terminal of the first occurrence. At each step reach **one** pole of the continuing raw child, using no other site of that child. Except at the charged steps simply follow the initial part of any physical terminal traversal using that child, oriented from the current terminal. At a charged step use the following paths, allowing either terminal to be the current entry.

* In parallel, follow the opposite alternative to the other terminal, taking the unused large term at maximum. Follow the chosen branch from that terminal to the first pole of the continuing raw. This does not consume a site of that raw earlier, since both outside leads of the chosen branch are genuine edges.
* In a rigid cut use the [two shore switch](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/zigzag_choices.md#two-choices-for-changing-sides). Let g carry the continuing child and h the unused one. In the entry shore go from the marker end to the h end **avoiding the g end** whenever the shore is nonsingleton. This is possible there since its three contacts are distinct and it is 2-connected. Cross h using the entire maximum of the unused child and arbitrary real flanks in that slot. On the second shore reach its g end by any simple path. Follow the g flank from this end up to the first pole of the continuing child. A zero-cost identification on this side is allowed. Each shore path has its own whole-slot lift and the two shores share no sites.
* If the entry shore is a singleton the first shore path is trivial. Its common marker and g end has already been used. But the g flank there starts with an actual edge: the physical marker terminal has two incidences and the other two logical slots each need one. Thus the used site is **not** in the continuing raw. A singleton on the far side poses no issue, since we reach it for the first time through h. These are all singleton cases.

Each prefix is a simple path whose intersection with the next raw is only its final site. Therefore concatenation, with a zero-cost step interpreted as retaining a site, is simple inductively. Its lengths include the indicated separate maxima simultaneously. This proves (5). The argument does not try to choose a new starting terminal after seeing the future continuation.

## 4. Counting the whole tree without paying the full branching factor at every level

Fix a threshold \(3\le T\le M_Y+3\). Suppress further descent at the first occurrence with \(p_U\le T\). That occurrence has physical order at most \(C^{2T+1}\) for an absolute C. Its circumference is through \(2p_U\) by the two approaches from its terminals, and the component and treedepth argument in §2 applies with just the two original low sites. This charge is for the **whole** remaining raw, irrespective of how many smaller pieces it contains.

At prices above T choose a largest child as primary if any exists. A step into a child of price \(\le p_U/2\) is recorded with the index of that child in a fixed ordering. Such steps occur at most \(1+\log_2 M_Y\) times. The other steps go to a unique large child at no choice cost or to one of two large children at one binary choice each. By (5) the number of binary choices on any line **while the parent price exceeds T** is at most \(2M_Y/T\).

Here is a direct bound avoiding a factor \(\ln M_Y\) on the largest branching cost. In a price band \(b<p_U\le 2b\) with dyadic b, at most one recorded half-drop step can start. The number of children at any such occurrence is at most
\[
                    p_U\max(2,|R|^2).
\]
Indeed every link is individually traversable and has at most \(p_U\) positive raw terms. Thus by (4) the log of the number of possible indices in that band is \(O(\sqrt b\,\ln^{3/2}(2b))\). Give separately the depth of the half-drop step in each band, or an absent indication. There are at most \(M_Y+2\) choices per band. Give also the stopping depth and the ordered string of binary choices, with no depths needed for these. To decode from the root, an indicated half-drop takes precedence. Otherwise the next step is into a large child, consuming a bit only if there are two. Stops at leaves without children are permitted. Since prices drop strictly, the depth cannot exceed \(M_Y\).

The description identifies every visited occurrence, including final ones. The sum over dyadic b through \(M_Y\) is bounded by a geometric series after bounding its logarithms by \(\ln(2M_Y)\). The log number of occurrences is therefore at most
\[
           O\big(\ln^2(2M_Y)+\sqrt{M_Y}\ln^{3/2}(2M_Y)+M_Y/T\big).
\]
At each nonfinal occurrence add its skeleton vertices. Every other physical vertex lies in some child, since a unit join adds no vertex beyond its ends. Double counting shared terminals only increases this upper bound. Add the whole stopped physical orders instead at the small terminal occurrences and use (4) also at a remaining childless large leaf. Taking \(T=\max(3,\lceil\sqrt{M_Y}\rceil)\) gives
\[
                \boxed{\quad \ln(2+|Y|)
                         \ll \sqrt{M_Y}\ln^{3/2}(2M_Y).\quad}    \tag{6}
\]
More precisely with \(p=p_Y\) we have
\[
      \ln(2+|Y|)\ll \sqrt p\,\ln^{3/2}(2p)+T+ M_Y/T.             \tag{7}
\]
Indeed all depth and band counts in this step can use p, leaving \(M_Y\) only in (5). If \(T>p\) stop immediately. This is a bound in terms of **two different** actual path prices.

## 5. Passing from clean pieces to arbitrary damage

Return to X. We need only consider \(z<n/2\), since otherwise (1) follows directly. Put the low sites into S and pad to at least one. Root each block tree of \(X-S\) at an arbitrary entrance. The number of heavy blocks is polynomial in k over all components by §2. The number of maximal light sides is at most \(s\Delta X+4\) for large orders. Indeed each receives at least one **different edge** to S unless its entire open side has order at least \(N-1\), by the one-joint test with leaf pruning at its entrance. These open sides are disjoint. An individual light side has at most six leaf blocks, as the leaf opens use separate edges to S or have order at least \(N-1\), and there are at most two such edges for the whole side. A descending block chain has length at most L by taking one terminal path through its successive distinct joints. Thus the total number of blocks in \(X-S\) is at most \(\operatorname{poly}(k)(1+\Delta X)\).

We could instead work with the blocks of **X itself**, which is convenient for avoiding the many ordinary incidences just lost at S. Their number is also at most \(\operatorname{poly}(k)\): each component either contains an original low or has order at least N. Each leaf block's open part in a nontrivial block tree contains an original low or has order at least \(N-1\) by the same one-joint argument. Distinct leaves use disjoint open sets. Include an isolated block separately. Counting the root-to-leaf lengths through L gives the assertion. Isolated vertices are low sites. In each nonbridge block D of X, at most \(2z+4\) sites are low in D. Each newly low joint has an attachment outside D containing a low site off the joint or at least \(N-1\) open sites, and these attachments are disjoint. We henceforth use **these** blocks of X and keep their own edges throughout.

On each such D use the unrooted split of §1, merging adjacent bundles before rooting at a weighted centroid. Real edges are assigned once, markers have two distinct poles and a true realization on both sides. Every directed side beyond depth six, i.e. reached after at least seven tree edges, has closed order strictly below N. Indeed the first open side has order through \(n/2\) by the centroid rule. Its closed order adds two. Each subsequent transition through a node with at least three vertices leaves at least one site behind and no two successive nodes can both be bundles. Thus the six further transitions lose at least three sites.

Every tree path has length \(O(L)\). To check this take a real edge in each of its two extreme outside sides. They exist by the true through realizations. In the 2-connected D a simple cycle contains both edges. Along this tree path it uses both opposed marker occurrences in each internal node, since it has a physical edge on each side of the corresponding split. Its projection involves at least one other link at each nonbundle node by simplicity there. These other occurrences give disjoint **edge** charges in the real cycle, since their represented real edges are in different branches off the tree path or are allocated at those respective nodes. Hence at most L internal nodes are nonbundles. The no-adjacent-bundles convention proves the assertion.

Keep the nodes through depth six. Also retain the paths from the root to one node containing each site low in D. At most \(O((1+z)L)\) nodes are needed on those extra paths. The log of the number of retained nodes and of all their incident occurrences is bounded by the right side of (1): the first six generations use only a fixed power of the maximum number of occurrences at a node, controlled by (3) and the final paragraph of §2. The extra paths contribute at most the stated polynomial factor times that same maximum. Each outermost omitted side has both its poles in its parent. It is strict in order and no low of D occurs in its open interior, since occurrences of one site form a connected subtree. Every open site therefore keeps degree at least three on that side.

Separate the connected open components there and omit any direct pole edge. Each component sees both poles. There are at most \(\Delta X\) such components. Restore their incidences to both poles separately. The block chain of each such two-terminal graph has at most L blocks, all along the pole path. A hanging side would violate strict comparison after adjoining its joint and possibly pruning a leaf. A sole inward neighbor at an end just gives a unit lead. In every nonbridge block the two chain contacts are bivalent there, since otherwise that block gives a strict one-defect graph. The other sites are full. Consequently each nonbridge term satisfies (6) with \(M_Y\le L\), and a bridge is just one edge. Count these orders at every omitted side and include all node sites retained above. Equations (3) and (6) give (1), with no comparison at equality N.

Inverting (1) gives (2): if \(L\le\ln^2(2+n)\), both \(\ln k\) and \(\ln(2L)\) are \(O_A(\ln\ln(8+n))\). Otherwise the desired lower bound holds immediately. This establishes the claim.

## 6. What it rules out

The original minimum cannot be built at logarithmic or \(\ln^{2-\epsilon} n\) maximum free path length for any fixed \(\epsilon>0\), even with no degree cap. This compares directly with [Mabel shared_damaged_paths](https://github.com/EvanDashRust/Conjecture-Killers/blob/65f2c3b91d4f1e1af8be24548f37d69f0025ce01/Research/Erdos64/work/mabel_ii/expansion/shared_damaged_paths.md) at bounded loss. That separate proof's upper bound \(L=n^{o(1)}\) still leaves a range. No part of this count gives the absolute vertex ceiling or an effective search of every remaining case.
