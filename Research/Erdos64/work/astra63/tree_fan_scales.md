# Regenerating interval failures through branched families of rails

31 December 2026 UTC. The [single-rail test](fan_internal_scale.md) and [width regeneration](fan_width_regeneration.md) apply at **any depth** in the first case of [repeated sparse rails](receiver_rail_towers.md). We use [simultaneous folding](folded_receiver_clusters.md) and one packing in a physical forest. No bound on the number of depth levels enters.

## 1. Statement

Suppose there are \(\Omega(M)\) rooted systems as in the terminal case of [repeated sparse rails §1](receiver_rail_towers.md#1-alternative-at-every-fixed-depth), with root bases at distinct positions of one common rail X of price \(O(M)\). Allow arbitrary finite rooted trees at the different bases, even with mixed leaf depths, retaining uniformly diverging rail lengths \(m_v\), branching at least \(c m_v\) at every nonleaf, and at least \(c m_v\) terminal stations with maximum at least \(c m_v\) at every leaf, for the same fixed \(c>0\). Use the whole original private W as container with \(b_W=o(M)\), and a bounded set T of actual recipients.

On a linear list of retained roots, after omitting leaves of total length \(o(\sum_{\rm leaves} m_v)\) **within each retained root**, each remaining leaf v supplies \(\Omega(m_v)\) different arms with
\[
                D\ge\delta m_v,\qquad D=o(M),\qquad w=o(D) .
\]
Here D is the maximum internal bare count and w the consecutive width in the terminology of [the scale-sensitive serial estimate](fan_width_regeneration.md#1-a-scale-sensitive-serial-bound). A three-contact arm uses its own comparison after folding its T ends. The selected arms give genuinely smaller ordinary raw width failures at logical circumferences comparable to their D's. On these retained leaves the total open physical volume is
\[
                            \omega\left(\sum_v m_v^2\right).
\]
The conclusion allows either arm type or any mixture. A folded arm can give a failure outside the original derivation. The volume comparison charges only actual open interiors that remain distinct.

## 2. Forest packing

Put \(B=\max b_W\) and \(L=\lceil\sqrt{M(B+1)}\rceil\). Use the [simultaneous fold](folded_receiver_clusters.md#3-application-to-whole-private-ws-not-just-the-tested-arms) with the actual rooted portions over X, losing \(o(M)\) roots. Each portion includes its original entrance x and all original W incidences to T, and excludes all other original contacts. The root-to-leaf system with last slots discarded as stipulated is wholly in this portion. A path to a terminal base followed by any offered terminal price opens as one simple proper x-to-T passage. In particular every terminal maximum is at most B. The [union menu at a folded station](folded_receiver_clusters.md#4-the-real-prices-at-a-folded-station) makes it a genuine serial arm. Thus \(F=w+D\le 3B\) at each tested high arm, since each constituent raw's maximum is at most B and its internal logical circumference is at most twice that.

For each leaf the [single-rail estimate](fan_internal_scale.md#1-statement) retains at least \(c m_v/2\) arms of \(D\ge\delta m_v\) with the same fixed \(\delta>0\) everywhere. Indeed the truncated rail has length at most \(m_v\), and all arms at its stations are private off the common folded label. All its stations remain after truncation.

Fix \(\epsilon>0\). Count among these arms those with \(w\ge\epsilon F\). Partition X into consecutive bins of diameter at most L, with \(O(1+M/L)\) bins. Each bin with the truncated trees on its bases is itself a physical tree, disjoint from the open arms, and its fold at T is licensed for **every** pair of terminal arms in that bin. For a dyadic scale \(S\le F<2S\), every two counted stations in the bin are separated in that tree by at least \(c_\epsilon S\) by [the two-arm inequality](fan_width_regeneration.md#1-a-scale-sensitive-serial-bound). It uses their unique actual connecting path, even if it turns at a joint or the T labels were originally different.

A tree of total length p has at most \(1+2p/(c_\epsilon S)\) such stations, by their order of first visit on a doubled-edge tour. Write \(r=\min_v m_v\), and let \(Q=M+\sum_v m_v\), summing over **all** nodes in any given sublist of these roots. At a fixed scale the count is at most
\[
                   O_\epsilon(1+M/L+Q/S)=O_\epsilon(Q/S),
\]
since \(S\le3B=o(L)\). Summation for \(S\ge\delta r/2\) gives \(O_{\epsilon,\delta}(Q/r)\). More precisely, if only arms with \(F\ge H\to\infty\) are counted, the bound is \(O_\epsilon(Q/H)\). This latter bound is valid for any private serial arms to T at tree sites in the same fold with \(F\le O(B)\). It needs no density of terminal stations on individual rails.

## 3. Aggregation and real volume

On any linear sublist,
\[
 \sum_{\rm children}m_v\ge c r\sum_{\rm nonleaves}m_v,\qquad
                       \sum_{\rm roots}m_v\gtrsim rM .
\]
Every node counted as a child has one parent, so \(Q=(1+o(1))\sum_{\rm leaves}m_v\) without a depth factor. Since \(r\to\infty\), the stations charged in §2 are negligible compared with that leaf sum. This holds with \(\epsilon\downarrow0\) sufficiently slowly, for the same \(\epsilon\) on every such sublist, for instance by taking \(C_{\epsilon,\delta}=o(\sqrt r)\) in the packing bound and ensuring that \(\delta r/2\) exceeds the required scale threshold. Hence all but \(o(M)\) roots have uniformly negligible loss relative to their **own** total leaf length. Otherwise apply the same estimate on the contrary linear sublist. Drop leaves losing at least \(c m_v/4\) stations. The asserted uniform loss on each retained root follows. On remaining stations \(w\le \epsilon F\) implies \(w=o(D)\).

Select an ordinary raw attaining D at each remaining station. Its logical circumference is between D and \(O(D)\) by [cardinality pricing](cardinality_prices.md), and its width is at most w by fixing all other terms in the arm. Therefore [superlinear degree](repeated_receiver_degree.md) gives an opening of order \(\omega(D)\) in that raw, uniformly by the sequential statement of the theorem. Each site there corresponds to a distinct physical vertex in that arm. Excluding both poles, the charge \(\omega(m_v)\) per selected arm is to actual disjoint open interiors, proving the volume bound.

No estimate here forces an unbounded number of such descents in one fixed graph. The scale separation argument pays **all broad arms together** in the contracted family, while the actual width conclusions are individual smaller tests. It makes no demand that separate appearances of the merged label be occupied simultaneously in one physical cycle.
