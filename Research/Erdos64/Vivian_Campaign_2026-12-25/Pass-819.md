# Pass 819 — Broken Chain: an absolute whole-ring identification bound from bounded-price ordinary blocks

**Status: exact stronger reassembly/minimality reduction; not an absolute bound on the number of real links.** Pass 815 eliminated a positive density of identified joints from a thin corridor. We can now concentrate all the identified joints of its entire maximal series ring into the bounded-price ordinary bank. A sharper variant of the smaller-order comparison gives an explicit absolute bound on their total number depending only on the fixed bank price cutoff, not on any uncontrolled physical orders. As a result the large-gap escape in a Pass 815-type thin ball can be moved into a ring in which every receiver is itself a genuine 2-connected block. This materially simplifies the remaining physical problem but does not bound the count of ordinary bridging links.

## 1. Unpack the whole actual class into nonbridge blocks

Use the exact maximal-class geometry of Passes 668, 669 and [816](Pass-816.md). H is a true vertex-minimal one-defect dyadic-free graph, and Q is one nontrivial whole two-edge-cut series class, of k edges. The original physical components after removal of Q form a cycle. They have no internal bridges (maximality of Q) and their actual block trees are serial from one class contact to the other. All contacts are distinct except for a possible singleton original defect q.

Unpack every nonsingleton component into its real nonbridge blocks. Each ordinary block has two distinct bivalent chain contacts and full other degrees, by the strict smaller-order comparison. If a genuine q lies internally in a nonsingleton component, it is not an articulation (degree two, while two incident nonbridge blocks would require at least four). Thus at most one actual exceptional block contains q; all its nonterminal sites except q are full, and each terminal inside it has degree at least two. Any other block's contacts must both be bivalent, even if it adjoins that exceptional block. If q is singleton there is no exceptional block.

Let m be the total number of actual nonsingleton nonbridge blocks on the cyclic list, let f count the joins by identification between adjacent block ports, and let η be 1 if the original q component is a singleton and 0 otherwise. Then the physical order, edge count, and cross-cycle length set are exactly
\[
 n=\sum_i w_i-f+\eta,\qquad
 |E(H)|=\sum_i |E(B_i)|+k,\qquad
 {\cal S}=k+\sum_i L_i ,
 \qquad k=m-f+\eta.
\]
Here L_i is the true uncharged port-path menu of block i. This representation charges the actual intervening real edges, not the number of virtual arcs. A singleton q is represented by one special two-edge link rather than an ordinary edge or identification.

For m≥3 the following is a valid **same-order reassembly**: permute and reverse any actual block copies, choose any f of the cyclic interfaces for identification, use ordinary edges at the others, reserving one nonidentified interface for the special two-edge link through q when η=1. These choices preserve the displayed vertex and edge counts. In the nonsingleton-q case that exceptional vertex stays within its actual block. All interior nonport degrees are unchanged; each ordinary block port obtains one new incident edge or merges with another port of degree at least two, so it is full. A special q link leaves exactly the one intended bivalent vertex. The resulting graph is simple: interfaces between distinct ports remain distinct, and for m≥3 two different blocks cannot share both of their contacts. Each internal cycle remains available in its own block. A simple cycle using multiple blocks must traverse all of them via one independent actual terminal passage per block (each interface separates successive blocks in the ring, and cannot be revisited by a simple cycle). Thus \({\cal S}\) and all internal cycle lengths are unchanged. The reassembled graph is an admissible dyadic-free witness of the same vertex-minimal order, with the same edge count. This is a physical operation, not a relabeling of a quotient with nominal unit length.

## 2. Explicit local replacement when the maximum prices are bounded

Let an actual private full-star two-terminal serial corridor, starting and ending in ordinary nonbridge blocks, consist of h actual ordinary blocks and f_Q identification joins, with the remaining h−1−f_Q joins real edges. It has an exterior bypass and does not contain the original genuine defect in its open part. Each block is strictly below N and both ports are bivalent. Suppose the true uncharged maxima satisfy
\[
                             p_i\le K
\]
for a fixed integer K≥5. **There is no upper bound on physical block orders.** Write w,d,p for the true corridor order and actual terminal extremes. With h≥K+1, the finite full_third comparison gives
\[
             p-2d\ge2h+1,\qquad p-d\ge2h,\qquad
                      w-d-1\ge p-d.
\]
Every block has an actual consecutive pair by the strict unit-passage theorem. Seed K of them; their independent pairs give an interval of width K and lose at most K² from either true seed extreme. Append the other whole menus since each gap is ≤K. Bridges have fixed price one. The result is a genuine full corridor price interval [a,b] with
\[
                         0\le a-d,\ p-b\le K^2.                 \tag{1}
\]
There is no use of the weak-price rate here, just the fixed bounded maxima.

A sharper version of the Pass 815 replacement now gives the explicit bound
\[
         \boxed{\quad f_Q<F_K,\qquad
                 F_K=4(K+2)\bigl(K^2+3(K+1)\bigr)+4.\quad}       \tag{2}
\]
For clarity perform the calculation directly, rather than invoking a block-density constant that would depend on the uncontrolled orders.

If f=f_Q>0 put \(e=f/[4(K+2)]\), \(t=(d+e+1)/(d+f+1)\in(0,1)\). As in Pass 815 the total vectors \((d_i+1,p_i+1,w_i)\) sum to \((d+f+1,p+f+1,w+f)\). Round the common fractional choice t by exact linear dependence in three coordinates to leave at most three fractional entries, then round those down. Form a new chain from the retained actual ordinary blocks joined **only by real edges**. Its prices and order satisfy
\[
 d'\ge d+e-3(K+1),\qquad p'\le t(p+f+1)-1,\qquad
                                      w'\le t(w+f).
\]
In the former bound the price lost in rounding is bounded irrespective of how large any physical block is. We have
\[
     d+f+1\le(K+1)h,\qquad p+f+1\le(K+1)h .
\]
The true upper-end target slack is therefore
\[
 \begin{split}
  p-\{t(p+f+1)-1\}
   &=\frac{f(p-d)-e(p+f+1)}{d+f+1}\\
   &\ge \frac{(2-1/4)fh}{(K+1)h}
     \ge f/(K+1).
 \end{split}
\]
The order slack is also strictly positive, since
\[
 \frac{w-d-1}{w+f}\ge\frac{p-d}{p+1+f}
                         \ge\frac{2}{K+1}
\]
(the first fraction is increasing in w and w≥p+1) and e/f=1/[4(K+2)]. These estimates remain valid if one retained or discarded component has arbitrarily large order. If f≥F_K, the lower price rises by at least K², the upper price decreases by at least K², and the physical order decreases strictly. Thus \(a\le d'\le p'\le b\) and w'<w. The new chain contains at least two blocks because \(d'\ge d\ge h>K\), while any single block price is ≤K.

Every real terminal price of the replacement lies in the original genuine complete interval (1). Its end port degrees are the same, its open vertices are full, and its internal cycles are actual copied-block cycles. Any new crossing cycle lifts to the old corridor with the exact same price. In the actual H this is a smaller admissible vertex witness, impossible. This proves (2) without an assumption on the corridor's order-to-price ratio.

## 3. Concentrate all ring identifications in the bounded-price bank

Suppose the original whole maximal series ring contains h ordinary nonbridge blocks of uncharged maximum price ≤K, with \(h\ge F_K+2\). They need not be entire original H−Q components and need not have bounded physical orders. Reassemble the whole block ring by §1, placing these h bounded-price blocks in one consecutive corridor and assigning as many of the f total identification interfaces as possible to its h−1 internal joins. This is exactly \(\min(f,h-1)\) identified internal joins. The other IDs can be assigned outside; preserve the special q link outside the tested corridor if η=1. If the selected bank is the entire nonsingleton list and no q block exists, retain a real closing link outside the bank (k≥2 guarantees there is one). The corridor then has actual distinct ends, is private and full-star internally, and the rest of the ring supplies its real exterior bypass. It contains no original global defect internally. All its blocks are still strictly below N.

This reassembled graph is still of true vertex-minimal order. Apply (2) to its bounded-price corridor. Since h−1≥F_K+1 we obtain
\[
                 \boxed{\ f<F_K
            \quad\text{for the entire original maximal series ring}.\ }       \tag{3}
\]
This bounds the actual total number of block identifications, not merely their fraction in the local thin corridor. In particular if the number of bounded-price ordinary blocks tends to infinity for fixed K, the whole ring can be reassembled so that **every one of its unbounded-price blocks is an individual physical 2-connected series component**: allocate all f IDs within the bounded bank, leaving all other joins as real edges. Each of those single blocks has the ordinary or sole exceptional actual port conditions. No new uncontrolled ID appears in a remote receiver. The number k of real ring links, the order and the exact cross-cycle spectrum remain unchanged.

In the thin-ball branch of Pass 815 the bounded-order bank from Pass 816 supplies h growing linearly in the original R and hence a fixed price cutoff K(A) with h≥F_K+2 at sufficiently large R. We may therefore assume, up to lawful same-order reassembly, that the **large-gap physical receivers are individual 2-connected blocks**, including at most one exceptional q-block. To identify the gaps after unpacking, note that if every constituent block of a physical component has maximum adjacent gap at most G, then their exact sumset has maximum adjacent gap at most G. One can follow a path of singly increased coordinates through the independent lists, forming a rising sequence of attained totals from minimum to maximum with steps at most G; adding other attainable totals only shortens gaps. Thus any large gap in the original component menu witnesses a large gap in at least one of its real nonbridge blocks. This is another reason the 2-connected reduction does not discard the large-gap escape.

## 4. Bounded-price block types already have a finite absolute order bound

There is also a useful finite type fact, independent of numerical proportional margins. Fix K. Consider all finite simple connected ordinary two-terminal graphs with bivalent distinct ports, full other degrees and no dyadic cycle, whose actual menu of simple terminal prices is a subset of {1,...,K}. There are finitely many possible nonempty menus. For each realizable menu define the minimum physical order of a graph realizing that exact menu in this class. These minima are finite natural numbers for the realized types; their maximum \(W(K)\) is finite and defined solely by K, not by N or H. No numerical enumeration or effective bound on that maximum is asserted.

Every ordinary block of a series ring in a true vertex minimum whose maximum price is at most K has physical order at most W(K). Indeed substitute a smaller realizing graph for that same actual menu, keeping its position in the block ring. Its internal cycles remain dyadic-free; external port incidences are the same joins, and crossing cycles have exactly the old price choices. New internal sites are full. The candidate may not itself be a single nonbridge block, but it is a legitimate physical two-terminal piece. If its order were strictly smaller we would contradict vertex minimality. Thus the bounded-price bank of (3) is also genuinely a bounded-order bank, with an existence bound independent of the unknown minimum.

The same finite-type observation holds for the one exceptional block, using the separate class of connected dyadic-free two-terminal graphs with internal port degrees at least two and at most one internal bivalent (all other sites full). Replacing an exceptional block by such a cheaper exact-menu representative retains at most the one allowed defect, with no assumption that its new degree at either completed port equals the previous high degree. If all other graph degrees are unchanged and the new ports remain full, vertex minimality suffices. No exceptional representative may be used to replace an ordinary block if the original q remains outside.

## 5. Resulting narrower target

Under the fixed-A near-linear-ball hypothesis, the entire class now has a bounded number of identified joints, which can all be put into its large ordinary bank. All remaining high-price receivers can be tested as actual 2-connected poles with two specified ports, at most one internal defect in the exceptional one, and strict sub-N order. Exact finite-type minimization means bounded-price pieces cannot hide arbitrarily large physical volumes undecorated. This removes both an uncontrolled number of internal articulations and the unbounded-order-at-bounded-price loophole. The outstanding issue is to prove a uniform terminal gap obstruction or a cheaper replacement within the remaining **2-connected large-price components**, using the actual all-shortening family, finite comparisons, and the lock geometry of Pass 818. We have not bounded their terminal maxima or the count of real class links. In particular (3) is not the target universal series-class ceiling; it bounds auxiliary identifications, not the real class size.

## Controls

[Deterministic whole-ring controls](check_pass819.js) test actual cyclic block reassembly with varying interface identifications and an optional singleton special link, verifying simplicity, vertex/edge counts and full enumerated cycle-length spectra. The exact integer slack checks deliberately include arbitrarily large component orders relative to fixed prices. [Receipt](check_pass819.txt). These are synthetic graph geometry and abstract arithmetic checks, not a census of dyadic-free minimal poles.
