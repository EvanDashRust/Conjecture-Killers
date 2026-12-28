# A wide slot can supply the remote exits itself

This note and [the count](wide_return_count.md) give a second entrance to a returned geodesic. They do **not** assume a large gap on the raw terminal spectrum of an ordinary body. The input is a single physical slot with a wide available interval compared with one cheap real path around it. The first step detects a gap on the **complement** of the slot. This complement may have two extra defects and need not be 2-connected.

## Statement

Let X be a simple 2-connected dyadic-free ordinary body below the [one-defect minimum](terminal_comparison.md#exact-reduction) N. Write s,t for its two bivalent sites. Use an actual [rigid opening](general_pole_geometry.md#physical-bodies-and-decomposition) of X. Its incoming marker st is absent. Assume the smaller-body test \(E(2+L)\ge1\) on ordinary bodies of order below \(|X|\), so each supplies a raw terminal interval of excess at least three. Here E is maximum upper minus twice lower on integer intervals and L the actual terminal menu. These hypotheses hold at the root of a [least-order weak failure](bounded_gap_singleton.md), and at any earlier rigid opening in its derivation. The test on X itself is not used.

Take an outgoing nonbare slot g between u and v offering every integer in
\[
                         [a,2a+c],\qquad c\ge1,\qquad w=a+c .
\]
Let Y be the physical graph with the interiors and edges of g removed and both anchors retained. Write \(d=\operatorname{dist}_Y(u,v)\). With
\[
             R=10^9,\qquad A=10^6(2R+2),
\]
suppose
\[
                                w>2Ad.                           \tag{1}
\]
Then there is a 2-connected block B, found in at most **two levels** in Y, with two actual exit sites x,y and
\[
      b=\operatorname{dist}_B(x,y)\ge w/(2A),\qquad
      [\alpha,\beta]\ \text{available outside B},\qquad
                        2\alpha-\beta\le500(2R+2)b.               \tag{2}
\]
Every outside return meets B just at x,y. All path choices between them in B close independently with that return. The interval may be a singleton. All distances count unit edges in the indicated graph.

The block has at least three directions **including any inherited boundary directions**, and the two exits in (2) lead to distinct real contacts of its chamber. A two-real-direction block with an extra marked site is allowed. In particular this theorem makes no claim of three real directions when one of s,t lies off the low base. The counts below include no hypothetical traversal of a mark. The output is useful for an actual phase test such as [Vivian 362](https://github.com/EvanDashRust/Conjecture-Killers/blob/f6d0dde0022a9c14628adb6ea32807d47a844136/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-362.md). As there, neither the signed estimate nor the existence of the geodesic alone forces a hit.

## A genuine large gap, on a different pair

The opened atom stays 2-connected, so Y is connected and replacing g by one edge gives a 2-connected graph. With roots u,v in Y the truncated deficit in [the site estimate](site_deficit.md) is at most two. Each endpoint off s,t keeps at least two other directions of the original skeleton, even at an identified contact. A coinciding marker end retains one other direction and costs only one, instead of its original mark. Thus the largest u,v return costs at least \(2d-2\).

Let P be the power just below \(a+d\), allowing two, and put \(r=P-a\). The entire interval on g closes with that shortest return. In particular
\[
           2r\ge c+d+1,\qquad r\le d-1,\qquad c\le d-3 .
\]
Every u,v passage of Y staying in that same band costs at most \(L=2r-c-1\). We have \(d\le L\le2d-c-3\). Consequently some return leaves the band. Its cost is at least
\[
                   2P-a+1=L+w+2 .
\]
All these conclusions, including existence of this gap, are valid before assuming (1). Under (1), set \(G=w,\ D=\lceil G/A\rceil-1\), so \(D\ge2d\ge L,\ K=(2R+2)D,\ G>10^6K\). Also \(a\ge G-d\).

Use as S the union of all u,v paths of length at most L in Y. The [low-core proof](proper_pair_trees.md#applying-the-obstruction-to-the-actual-core) uses no extra degree or connectivity input for the following conclusions.

* S is induced, connected, of diameter at most L. Between u,v and any two distinct sites in S there are vertex-disjoint flanks in S of total length at most L, allowing either pairing and trivial flanks.
* No high u,v path is contained in S. In particular an exterior component is present. Every proper passage through one such component between distinct contacts has price at least G.

Indeed the two low witnesses give a feasible half-integral linkage for the first assertion, integral by vertex-capacitated min-cost flow. A missing edge would then be used below \(L+G\). A high path in S is excluded by the short-potential argument there since \(G\ge2L\). Each component of \(Y-S\) has at least two contacts. A single attachment would separate the original opened physical graph even with g restored, since u,v lie in S. This is the relevant connectivity test. We have not declared Y an ordinary body.

## The marked chambers

Use [the incidence trees and low hull rule](two_level_gates.md#data-at-any-level) as follows. At level zero the base is S, the regions are the components of \(Y-S\) with their contacts and just the edges incident to the open component. At level one the host is a single nonbridge block of a level-zero region, and the base will be its own low hull. Both times the base is connected, at least two distinct real contacts occur in each region, and after adding the base back no open branch can hang at a single vertex. At level zero use also g for that last topological statement.

Take the minimal subtree of the block-site incidence tree joining the real contacts. Each is a leaf because the open component is connected. Every block node belongs to this real subtree by the no-hanging-branch test. Append a formal leaf at every boundary site off the base, once per site. At level zero these sites are just s,t when present. At level one they include inherited omissions as specified below. A site originally internal to a nonbridge block can appear with its incidence to that block and the new leaf. There is no physical edge to a formal leaf.

Keep each nonbridge block with at least three incident directions in this augmented tree as a center, **including** a center with only two real directions. Every remaining nonbridge block has exactly two exit sites and full physical stars elsewhere. Both exits are bivalent in the block by N. Such a block is proper in X, since it misses the interior of g, and it has the smaller-body interval. Keep the real contacts, branching sites, all sites at centers and all boundary sites in the tree representation, with formal leaves recorded. Here the sites at centers refer to their incidence sites in the augmented subtree. Compact the other consecutive blocks into chains between retained sites. A nonempty chain either has a single bare unit edge or supplies an interval \([\ell,2\ell+1]\) since each ordinary block contributes at least three in excess and k such blocks have at most \(k+1\) ordinary joining edges. Two consecutive bridges cannot meet at a suppressed site of full degree. The full chain interiors are private.

Make the depth cuts of [the count](wide_return_count.md) and trim to surviving real contact leaves. At each level before continuing, test whether two accessible exits at any center in a retained piece are at distance above D, measured inside their original block. Accessible means that the corresponding tree directions lead to real contacts of this piece. If so, at the **first** such level select an outside interval as below. Otherwise every such turn is short. Real contacts contained in an active block are accessible, since their leaf incidence could not have been cut while retaining the block. The formal leaves never need short turns to themselves.

## One refinement

Suppose there was no stopping pair at level zero. At an active center B, test all pairs of accessible exits, restricting to pairs at the unique contact k if a contact of S lies in B. There cannot be two such contacts, by proper separation and the short turn bound. This is exactly the [tested-pair construction](two_level_gates.md#the-available-pairs-including-a-contact-inside-a-block). For each pair choose outward directions in the retained piece to real contacts and take shortest turns at all other centers. Stop each flank at the first S hit. No variable chain is cut in its interior. The two flanks have distinct tips, miss B except at the required ends, and their interiors miss S. Every path in B between the exits now gives a proper passage. The possible fixed price on the flanks is at most K, and their independent chains give
\[
                      [a_0,2a_0+c_0],\qquad a_0\ge G-K-D,\quad c_0\ge1.
\]
Indeed a shortest internal turn costs at most D, yet the resulting passage costs at least G. The flanks must contain a variable chain. Store the two flanks separately for each tested pair.

Closing the passage by a shortest S return costs at most another L. The [low-hull band calculation](two_level_gates.md#simultaneous-low-hull-inside-a-block) shows that all tested pair prices in B are at most \(H_0=10K\) or at least \(G-K-D\). To see it, write M for the fixed part including the S return, so \(M\le2K\). The preceding power Q at a shortest internal turn of cost q satisfies \(0<Q-a_0<M+q\). Staying in the band forces the internal cost below \(M+2D\). Moving to the next band costs at least \(a_0+c_0+q+2\), by the upper test at q.

Take the union \(S_B\) of all tested paths through \(H_0\). It contains every accessible exit and has diameter at most \(2H_0\). Any two sites of \(S_B\) have disjoint flanks within it of total cost at most \(H_0\) to the ends of one tested pair. The same half-flow proof applies, requiring a sink at k when testing only its pairs. Thus \(S_B\) is induced and every proper level-one passage has length at least \(G-K-D-H_0\ge G/2\). Every lost incidence of the active block off this new base is represented by a boundary site at level one. This includes an inherited s or t if present off the base and unused directions at the tree trimming. No new real exit is inferred from such a mark.

## Why level one cannot have a surviving pair

Suppose the second test also finds no distant accessible pair. If a retained level-one piece still contains two real contacts of the region, take their tree route. Choose shortest central turns and the chain intervals again, restricting to successive real contacts if necessary. The fixed price is at most K, giving an interval
\[
                        [a_1,2a_1+c_1],\qquad a_1\ge G/2-K,\quad c_1\ge1
\]
in addition to that fixed price.

The three variable intervals now have lower endpoints \(a,a_0,a_1\). The first is **g itself**. Here are the actual cycle tests.

1. The third passage, between two contacts in \(S_B\), extends by the disjoint \(S_B\) flanks to a tested pair of B. Use that pair's stored level-zero flanks, with tips i,j in S. In turn use disjoint S flanks from i,j to u,v. Close by g. All three intervals are independent.
2. For the last two intervals use the same choices through i,j and a shortest S return instead. For the first two take a shortest turn in B between the tested exits and use the S flanks and g.
3. Individually use g with a shortest u,v return, the level-zero flanks with the short inner turn and shortest S return, and the last passage with a shortest return in \(S_B\).

Each test is simple. At all interfaces the only common vertices are the named ends. First-contact trimming and the anchored-pair rule ensure this even when a contact is inside a block. The fixed cost in each test is at most \(30K\). The three individual preceding powers exceed \(G/4\) and each differs from its own lower endpoint by a positive amount below \(30K\), by the strict band inequalities. Both consecutive pairs of powers are within \(90K\) of a power and hence consist of equal powers. But three times this common power is at least \(G/4\) from every power, contradicting the triple test within \(120K\).

Thus no retained piece at level one has two real contacts. [The count and cuts](wide_return_count.md) exclude this situation with no stopping pair, using g as an extra link and the original s,t as the two genuine degree marks.

## Return selection and scope

At the first stopping level choose a center with the largest accessible pair distance there. Use [the physical return selection](returned_exits.md#building-the-return-in-that-chamber). If the block contains two or more contacts, take a closest pair in its **base** distance so a shortest return in the base misses all other sites of the block. A shortest path inside the block costs at least \(G/2\), by splitting at successive real contacts. Otherwise use a maximizing pair, or the one contact with a farthest accessible exit. This costs at least half the maximum intrinsic distance. Follow the selected tree branches to their first real contacts, with shortest turns in other centers and all full intervals on the chain parts, and close in the current base. Every turn fixed in these flanks costs at most \(2b\). The fixed part thus costs at most \(2(2R+1)b+20K\), giving (2) since \(b>D/2\) in this second case. This argument uses only the two accessible real directions even if B was retained on account of a marked third direction.

Consequently a putative escape from **both** entrances to a returned geodesic must keep every ordinary gap under its threshold and every such slot width at most \(2Ad\) in its own local physical complement. This is a restriction on an actual placement, independent of the order of the host. No bound on d, on prices outside the supplied intervals, or on the common logical circumference in [the order calculation](bounded_gap_cutoff.md) follows just from this alternative.
