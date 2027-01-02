# The detour ratio must diverge above the hole itself

2 January 2027 UTC. The [class-count elimination](leviathan_mixed_block.md) leaves a pair with very high price ratio. This might, on its own, just record the original hole. We show that **even after deleting all prices below the hole**, some one pair still has high ratio. We obtain a connected physical open set witnessing the difference, with no arity restriction on its new boundary. This uses [same-pair detour](leviathan_pair_detour.md) and the guarded inputs there.

## 1. The claim

Take Z with true labels L as in [the same-pair theorem](leviathan_pair_detour.md#1-result), with strict order including labels. All exterior paths below are actual paths in a common simple dyadic-free host. Assume there are at least two labels. For integer \(a\ge1,\ b>6a+4\), suppose
\[
       \text{all proper prices are at most a or at least b,
                       and some price is at least b.}
\]
Assume any two labels are connected outside Z by a path of length at most h. Count z sites below degree three in Z with their incidences.

At each pair admitting a high price, let \(d^+_{xy}\) denote the **least** price at least b. As usual \(p_{xy}\) is the true maximum. For every fixed \(R\ge1\), at a sufficiently large constant depending only on R and the fixed inputs,
\[
        \boxed{\quad b\ge C_R(1+a+z+h)\quad\Longrightarrow\quad
                   \exists x\ne y:\ p_{xy}>R d^+_{xy}.\quad}       \tag{1}
\]
In particular, if \(a+z+h=o(b)\) and b tends to infinity, the largest ratio among the high-price lists alone tends to infinity. No assumption on any low-price membership of the final pair is being made.

## 2. A site missed by every low passage

Let F be the union of all proper paths of price at most a, adding all labels as sites even if isolated. Take a proper path P of **least high price among all pairs**, say p. Its middle site at coordinate \(\lfloor p/2\rfloor\) is not in F.

Otherwise from the middle take a path of length at most a to a true label, internally ordinary, using a low witness. Every visit of this approach to P must have coordinate within a of the middle coordinate. Indeed prior to a first section cheaper than its P-coordinate span this follows by summing absolute displacements. Such a first shortening section between successive P visits would give a shorter proper path with P's ends. Its new price would have to be at most a. Thus the section would join the first a positions to the last a, impossible at its starting point. The argument allows visiting a P endpoint as the final contact, which is then ruled out by the same displacement estimate.

The final label is therefore different from the two P ends. Use the tail from the last P hit out to the label and the first portion of P to that hit. This is a proper path between different labels, with price at least \(\lfloor p/2\rfloor-a>a\) and at most \(\lfloor p/2\rfloor+2a<p\). This contradicts the choice of p. The argument is a global-pair form of [the midpoint shortcut test](shared_weighted_spheres.md#5-why-the-largest-crossing-is-bounded).

Take the component U of the ordinary graph outside F containing that middle site. It has at least two distinct actual exterior contacts on F since P has distinct ends there. The next argument applies to **any** component off F with at least two such contacts.

## 3. Two fixed links for every new pair

Let \(Y=N(U)\cap V(F)\), with neighborhoods in the test on Z and its incidences. Keep U and all its incidences to Y. Its open sites have no further losses, so there are at most z low sites. Its order with all these labels is still strictly below N.

For any different \(c,d\in Y\), fix disjoint approaches in F from c and d to **distinct original labels**, without intermediate labels. Their summed price can be at most \(2a\). If both are labels take trivial paths. For an ordinary contact take one witnessing low path through it. With one original label already taken, go toward a different one on that witness. For two ordinary contacts use the union of their two witnesses. No single deletion can stop both from reaching the label set, since a surviving contact can follow one side of its own witness. Thus vertex Menger gives both paths, stopped at their first labels. Disjointness bounds their total length by the size in edges of that union. This works even if F is disconnected.

Let the resulting true labels be x,y and the combined price be t. **Every** proper c,d price l through U now gives a proper x,y price \(t+l\). It exceeds a since it uses an ordinary site outside F, hence is at least b. In particular all the proper minima in this new test are at least \(b-2a\). Also each pair in Y has an exterior path of length at most \(h+2a\) off U, by joining the chosen approaches with the given exterior between x,y and erasing loops if necessary. These exterior paths are used individually.

Apply [the same-pair conclusion](leviathan_pair_detour.md#1-result) at ratio \(2R\) on this test. If the constant in (1) is sufficiently large, we have a pair c,d with proper extrema \(l_0,l_1\) satisfying \(l_1>2R l_0\). Use its fixed true approaches. Then
\[
                  p_{xy}\ge t+l_1>R(t+l_0)\ge R d^+_{xy}
\]
since \(t\le2a<l_0\). This proves (1).

## 4. Actual receiver

For a requested fixed R choose the parameter \(R'\) of [Vivian 860](https://github.com/EvanDashRust/Conjecture-Killers/blob/ae8f9e26/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-860.md) sufficiently large **before** the growing receiver test. In its notation
\[
     K=\lfloor\min(K_*/2,(W+1)/(4R'))\rfloor,\quad
     L_{\rm span}=\lfloor\theta K\rfloor,\quad
           a=K+L_{\rm span}-1,\qquad b=W+S+2 .
\]
Use \(h\le L_{\rm span},\ z\le1\) in the individual owner. Since \(b\ge4R'K\) the premise of (1) holds eventually by this fixed choice of \(R'\). The price hole and presence of a high price come from the saturation and uniform cutoff in that pass, with its original comparison hypotheses. Thus at a fixed positive density of surviving pure sites, **each** incident owner of span at most \(L_{\rm span}\) has a real pair in different low-maximum classes whose maximum exceeds R times its least price in the high band. All choices use the same saturation run. The cutoff in this strengthening can be smaller than the one in the direct [mixed block proof](leviathan_mixed_block.md#4-return-to-the-short-span-owner).

A high and low price at a common pair with all high prices in one bounded ratio is insufficient. This does not rule out a genuinely wide high band or a long-span owner. In particular the statement does not imply a ceiling on the actual series ring.
