# Length consequences of independent cycle switches

Let H=G−st for a simple cubic 3-connected graph G, with terminal distance d and longest simple terminal-path length b. Let C,D be two disjoint odd cycles avoiding s,t. Apply `OddSwitches.md` and contract C,D in H to c,z. Let M be the minimum length of an s–t walk through both c and z in this unweighted quotient, counting an edge between c,z as usual. For a selected switching cycle through st, remove st. Each of its four choices uses the same set of edges outside the two rims, and contracting gives a walk visiting both marks. The maximum of the two complementary total arc lengths on an odd rim Z is at least ceil(|Z|/2), including when the intersection has several pieces. The switches can be made independently. Consequently

    b ≥ M + ceil(|C|/2) + ceil(|D|/2).

For any real 1-Lipschitz vertex labeling f of H with f(t)−f(s)=d, let osc_Z(f) be its maximum minus minimum on Z. A shortest simple s–t route in the contracted graph can jump between physical attachment sites at most once per contracted vertex. Its ordinary edges gain at most one per unit in f, and these two jumps gain at most osc_C(f)+osc_D(f). Hence

    b−d ≥ (ceil(|C|/2)−osc_C(f)) + (ceil(|D|/2)−osc_D(f)).

One can take f(v)=dist_H(s,v), or optimize over such Lipschitz functions. Each summand is at least one because an odd rim's metric diameter is at most floor(|Z|/2). Short projected windows on distance layers yield more than the parity-only spread. If the simultaneous contraction preserves terminal distance, the first inequality gives the full sum of half-perimeters as additional width.

## Cycles disjoint from a shortest terminal path

Take a shortest s–t path P and any cycle C disjoint from it. If |P| in vertices is at least three, there exist three vertex-disjoint C–P links with distinct feet at each end by 3-connectivity and Menger. Trim each link to have interior disjoint from P,C. The virtual edge st cannot occur after this trimming. Let l₁,l₂,l₃ be their lengths, let x₁<x₂<x₃ be the positions of their feet on P, and write w=x₃−x₁. For each pair i,j replace the P interval between its feet by the two links and the longer arc of C. All these are simple terminal paths. The sum of the three shorter intrinsic distances between their three C feet is at most |C|, by comparing each to the perimeter arc between consecutive feet avoiding the third. The three P gaps sum to 2w. Averaging the gains gives

    b−d ≥ ceil((2|C|−2w+2(l₁+l₂+l₃))/3).

In particular, if b≤2d and P has at least three vertices, then every cycle C off P satisfies |C|+3 dist_H(C,P)≤3d/2+w≤5d/2. The result applies to even as well as odd C. The two-thirds averaging coefficient accounts for all three choices of pair; for the bare three-link configuration it can be tight by equalizing their gains. This restriction is independent of whether C is itself a power-of-two cycle.

For an odd C the original P interval and the two alternatives on C can be made to give three distinct lengths. Let gᵢⱼ be the gain of the *shorter* C-arc reroute; they are all nonnegative by shortestness of P. The triangle inequality among the three intrinsic distances on C and g₁₃≥0 give g₁₂+g₂₃≥2l₂. One of those consecutive pairs thus has strictly positive shorter gain, and the longer arc improves it by a positive odd integer. In particular if g is the first positive excess in the global terminal-path spectrum, the selected pair offers gains 0, at least g, and at least g+1. Given k odd cycles in different components of H−V(P) with mutually disjoint foot windows on P, those replacements are physically independent. The terminal spectrum has at least 2k+1 distinct lengths and b−d≥k(g+1). Alternatively choosing in each window the pair maximizing the previous three-link bound gives b−d at least the sum of those individual bounds. The choice realizing the maximal bound need not be the pair proving three distinct lengths.
