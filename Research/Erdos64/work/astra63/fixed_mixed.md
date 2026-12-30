# A prescribed entrance and one real target in a block with restored bivalents

30 December 2026 UTC. Written strengthening of [the mixed movable count](mixed_movable.md). There is one family of exceptions to prescribing the entrance. The proof uses only [the zero-exception clean strand theorem](clean_strands.md#decomposition-and-clean-pieces) and elementary block and cycle arguments. It does not require an order bound.

## Statement

Let B be a finite simple 2-connected graph without a square or octagon. Fix **any** vertex s as source. Among the other vertices let R be the nonempty set of allowed real targets. Write Z for the set of bivalents other than s not in R. Assume that no two distinct Z sites are joined by a simple path of length two or six in B. Direct edges from every such site to one common exterior vertex, in a square- and octagon-free augmentation, suffice. One need not use this vertex on any tested path.

Unless B is an odd cycle with **both near-antipodes of s in Z**, some \(w\in R\) has a nonconstant simple s,w path-length menu whose difference gcd is one or two. For a cycle of odd length n, the near-antipodes are the two positions at distance \((n-1)/2\) from s. The exception is exact. For instance on \(0,1,2,3,4,0\) take \(s=0,\ R=\{1,4\},\ Z=\{2,3\}\). Both real menus are \(\{1,4\}\). Adding the two edges from the Z sites to an outside vertex creates only a triangle and a six-cycle in addition to the pentagon.

Indeed for an odd cycle only the near-antipodes have a difference of one, and all other differences are odd and at least three. On an even cycle the two positions at cyclic separation \(n/2-1\) from s give a difference of two, and they cannot both lie in Z by their mutual two-step path. If outside a cycle there is no real bivalent other than s, take any allowed target and apply [clean strands at zero internal exceptions](clean_strands.md#decomposition-and-clean-pieces). A common modulus larger than two would require a short path, impossible. In what follows the full vertices allowed in R can therefore be ignored whenever a real bivalent is available.

## 1. Deleting a target

Take a noncycle counterexample of minimum order. If a bivalent real target exists, we may restrict R to the bivalent real targets. Choose **any** \(w\in R\). Write a,b for its neighbors. The connected graph \(B-w\) consists of the block chain between a and b, allowing bridges. Any branch off it attached at a single site would still hang there in B. Every nonbridge block X has two different successive chain contacts x,y, allowing a,b themselves. Each contact is full in B since it has at least two incidences in X and one more toward w on the corresponding side. At other sites of X all B incidences remain.

Use as local source \(s_X=s\) if s lies in X. Otherwise use the contact on the side containing s, with a fixed approach to it from s. Use as local targets both contacts other than \(s_X\), together with the old real targets interior to X. There is at least one such target. Every local bivalent not so covered and different from \(s_X\) is an original Z site. All exclusions pass to X.

A local solution at an interior old target extends just by the fixed approach. A local solution at a contact extends also from that contact to w, following the block chain on its side, with no other X visit. This is disjoint from the approach. In particular when s lies outside X, the only contact that can be a target is opposite the approach. All lengths have the same added constant, preserving the gcd conclusion by containment. Thus by minimality X is an odd cycle with both near-antipodes of \(s_X\) in Z. The cycle cannot be a triangle, since at least one other contact is allowed.

There cannot be two or more nonbridge blocks. If there were, choose one of these odd cycles X not containing s **in its interior off its contacts**. In a cycle of odd length \(n\ge5\) at most \((n-1)/2\) sites lie in Z by the two-step prohibition. Thus X has an internal bivalent \(w'\in R\) different from s, since at most two sites are contacts. Delete \(w'\) instead of w. In \(B-w'\), retain w and its incident edges, all the other original blocks and bridges, and the x,y arc of X avoiding \(w'\). They form a 2-connected subgraph. Indeed one can choose a passage in each remaining nonbridge block to obtain a cycle, and putting back these whole blocks preserves 2-connectivity since each shares its two contacts with the cycle. This subgraph is not a cycle, as another nonbridge block remains in full. This contradicts the deletion conclusion just proved for **every** real target.

If there is no nonbridge block, B itself is a cycle. The only remaining possibility is a theta: the two arcs in the unique nonbridge block and the path through w along the remaining chain give three internally disjoint paths with common ends x,y. This describes all of B. In particular for **every** path containing a real target internally, the two other paths make an odd cycle on deleting that target. The source projected onto this cycle has no allowable near-antipode there, including at the contacts x,y when they are different from that projection.

## 2. Source at a theta end

Let \(s=x\). Call a path active when it contains an allowed target. At most two paths are active, since their opposite cycles would all have to be odd. The lengths of the two other paths opposite any active one must differ by at least three: they have odd sum and a difference of one would solve the local test at y, equivalently the global test at the target via the tail from y.

An inactive path has length at most three since all its interior sites lie in Z. So there cannot be only one active path. Write \(a\ge b\) for the lengths of the active paths and c for the inactive length. Both a and b exceed c by an odd number at least three, so \(b\ge4\).

At a target on the a path, k steps from y, three available lengths are
\[
 a-k,\qquad b+k,\qquad c+k .
\]
Failure implies \(\gcd(b-c,a-b-2k)>1\), since \(b-c\) is odd. Hence every interior k giving gcd one is in Z. If \(a-b\ge4\) this forces both \(k=(a-b)/2\pm1\) into Z, a contradiction. If \(a=b\), the neighbors of y on both paths are forced into Z by \(k=1\), again impossible. If \(a=b+2\), then \(a\ge6\), and \(k=3,5\) give absolute second arguments four and eight. Thus both are in Z, the final contradiction here.

## 3. Source internal to a theta path

Let s be i steps from x on the path of length d. At least one other path is active. Otherwise deleting a target on the d path projects s to an end of the opposite cycle. The two inactive lengths are at most three and cannot differ by three, yet their sum is odd and the other end cannot solve the test.

Let A of length a be an active path avoiding s, and write b for the length of the third path. For a real target j steps from x in A there are lengths
\[
 i+j,\qquad d-i+a-j,\qquad i+b+a-j,\qquad d-i+b+j .
\]
The difference gcd divides \(b+a-2j,\ b+d-2i,\ 2b\), by subtracting the first length from the third and fourth, and summing these differences then subtracting the second minus the first. Since \(b+d\) is odd, this gcd is odd and nonzero. Failure therefore requires
\[
                    \gcd(a-2j,b)>1 .                 \tag{1}
\]
In particular b has an odd prime factor. Every position violating (1) is in Z.

Suppose first that the b path is also active. Now a,b have like parity and both have odd prime factors. If both were even we could take \(j=a/2\pm1\) in A, forcing two Z sites at distance two. So both are odd, and we may arrange \(a\ge b\). If \(a-b\ge4\) take \(j=(a-b)/2\pm1\), violating (1) by the oddness of b. If \(a=b\), the neighbors of x on both paths are forced into Z. If \(a=b+2\), the special case \(a=5,b=3\) yields an octagon. Otherwise \(a\ge7\), and \(j=3,5\) violate (1) because \(a-2j\) differs from b by four and eight. In every case we have a contradiction.

Finally suppose the b path is inactive. Then \(b\le3\), so \(b=3\). The two internal sites on it are in Z. Hence the neighbors of x and y on A cannot be in Z and \(j=1\) in (1) gives \(a\equiv2\pmod 3\). Any real target on A now satisfies \(j\equiv1\pmod3\). For \(a\ge8\) this forces \(j=3,5\) into Z. For \(a=5\) we have an octagon. It remains that \(a=2\). The d path cannot contain another real target, since deleting that target would project s to one end of the cycle with lengths two and three and the other end would solve the test. Thus the x and y neighbors on the d path are each s or in Z. Neither can lie in Z because of the b path. Both must equal s, forcing \(d=2\) and giving a square with A. This completes the proof.

## 4. Choice between two entrances

For a common fixed set of real ports, if one can choose the entrance from any pair of adjacent real sites, the conclusion is unconditional. Indeed only an odd cycle could defeat both entrances. Their two near-antipodal pairs then occupy three consecutive sites in Z, which is impossible. The same argument works for separation two or three, since the two pairs translated by that separation again contain sites two steps apart.

The output concerns genuine simple paths to a **single** chosen target. It promises a nonconstant menu of difference gcd one or two. This is weaker than promising two prices at distance one or two. The proof does not traverse the restoring apex and does not give simultaneous disjointness between paths selected in two tests in the same block.

[Finite controls](check_fixed_mixed.py) with their [receipt](check_fixed_mixed.txt) use direct path enumeration on cycles through length 30, eligible simple theta graphs with path lengths through 14, and 600 deterministic ear-extension samples. For each noncycle source, every bivalent with good gcd would have to be in Z in a counterexample. The script checks that whenever any target with bad gcd exists, these forced Z sites violate a two- or six-step exclusion. The controls are separate from the written proof.
