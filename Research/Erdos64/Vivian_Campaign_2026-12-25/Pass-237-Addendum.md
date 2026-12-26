# Pass 237 addendum — Endpoint reservation on an arbitrary number of hub labels

**Status: OPEN.** The endpoint-reservation proof of [Pass 237](Pass-237.md) works on any number t of deleted sites Y when F=J-Y is a pseudoforest. We give its general inequality, without claiming a four-hub exclusion.

Use Pass 234's quantities I isolates, L leaves, e terminal leaves, b original terminals of F-degree two, c_tree nontrivial tree components, and m=I+L-e. The remaining connected components are unicyclic. The m ordinary leaf/isolate openings project to a simple graph G2 on Y. Let A be the set of unordered label pairs that are **not** the ends of a two-edge path in G2, and a=|A|. A private length-four path on an omitted pair would close a physical 8-cycle using the two complementary length-two openings. All pure-cycle pair options and the private length-four triples below have to lie in A.

Separate the pure-cycle components and let C be their order, b_C their terminal count, p the size of the union of their available length-four option sets. These sets are disjoint across components. Put b_N=b-b_C and let c0 count pure-cycle components bearing no original terminal. A pure cycle with a positive number of terminals splits into at most that many marked runs when the terminal sites are removed. Pack triples in each run, so its order is at most three times the number of triples plus three times its terminal count. A terminal-free pure cycle similarly has order at most three times its packed triple number plus two. Each triple gives a distinct available pair. Since the option accounting is disjoint across components,

    C <= 3p+3b_C+2c0.                                          (8)

This simple packing argument also proves Pass 237's inequality (2) when c0=0, without needing the sharper rim length maxima for that particular inequality.

In the remaining nontrivial components, including trees, let B count branch sites and D_N degree-two sites. Their skeleton edge count is L+B-c_tree, and their branch incidence total is 2B+L-2c_tree. These follow by summing degree differences over tree and unicyclic components. Therefore B<=L-2c_tree. Define the potential W runs, q_N and delta exactly as in Pass 237, now with L+B-c_tree+b_N runs. Then

    D_N = 3q_N+2(L+B-c_tree)+3b_N-e-delta.

At least 2B+L-2c_tree-delta branch-neighbor incidences are available after reserving the endpoints. Put h=a-p-q_N. At any branch the available neighbors all have distinct Y labels, and every pair of them uses one of the h unoccupied hub pairs. For each specific pair, at most two branches can offer that pair: select those two neighbors at every offering branch. Even if a branch has more available neighbors, the same three-branch intersection contradiction from Pass 237 applies to that fixed pair (one marked neighbor of each of its two labels). A branch with d available incidences offers choose(d,2)>=d-1 pairs when d>=1. Summing the pair-specific counts therefore bounds total available incidences by B+2h, even if some branches have no available neighbors. Hence

    delta >= B+L-2c_tree-2h.

As the whole order is t+I+C+L+B+D_N, substituting q_N=a-p-h and B<=L-2c_tree gives

    |J| <= t+4m+3e+3a+3b+(C-3p-3b_C)-3I-4c_tree-h
         <= t+4m+3a+6+2c0-3I-4c_tree-h.                        (9)

Equation (9) is at the actual extremal comparison, not a bound on arbitrary hub-adjoined pseudoforests without the path comparisons. It is useful alongside the linear ceiling of Pass 234; it charges the precise missing hub pairs, terminal-free pure cycles, and residual unoccupied pairs. At t=3, c0=0 and I=c_tree=0 the values m=1,2,3 and a=3,2,0 directly give the earlier 22,23,21 contradictions. No unrestricted proof or new exclusion for t>=4 is asserted.
