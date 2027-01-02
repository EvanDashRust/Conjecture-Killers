# Restoring the original terminal scale in a short-path congruence

2 January 2027 UTC. This step uses the mixing construction only to retain most of the original terminal sites **on a single physical path**. When testing their exits we go back to disjoint paths in the original 2-connected graph. That change removes the polylogarithmic loss in the usable upper bound on a modulus.

## 1. Data

Use the [short support](width_short_support.md) at \(0\le\eta<1/53\), including its choice of \(a>\eta/2,\ b>\eta\). Write K for the original 2-connected graph of circumference p, \(h\gtrsim p^{1-\eta}\) for its original terminal count, A for the selected \(\Theta(h)\) terminals, and P for the physical path in U of at most \(5p/2\) edges containing A. Use \(L=\lceil\log_2(2h)\rceil\) and \(r=\lceil h^{1/2-\xi/2}\rceil\) as there. Thus \(p^{1/2-a}=o(r)\).

Let J be a cleaned terminal majority after \(o(h/L^3)\) explicit deletions in U, allowing also the implicit prunings, with the two-round skeleton on A as in [§3 there](width_short_support.md#3-keeping-whole-passages-through-later-suppressions). Let B be the central 2-connected block before the second round and T the resulting simple 3-connected graph on the anchors. Assume J is cleaned so that a simple through passage in each link has length at most \(C_0 r\), for **every** choice of passage. This is available by [the private cleaning](expander_gate_slabs.md#4-a-cleaned-graph) with the path budget in U. Let G be any graph containing K. If desired take G equal to K.

Allow a forbidden set Z of \(o(h)\) sites of G **disjoint from J**. This is separate from the counting set Q of the support proof, which may include sites of J. A permitted end pair consists of distinct anchors in J, with at most two specified links suppressed. After suppressing those links both anchors must reach the terminal majority and after any one additional site loss at least one must still reach it. The majority here and below is on A, not on G. Suppressing one link allows its ends and any distinct two anchors. At two links the [four-choice theorem](expander_physical_bags.md#3-two-edge-choices-with-physical-giants) applies with terminal mass, exactly as in [the majority proof](expander_terminal_majority.md#2-geometry-with-terminal-weights). The suppressed openings and the small parts cut off by at most one further loss contain \(o(h)\) terminals altogether by (2) of the support, deleting the relevant poles and the one lost site. This gives the same complement-of-two-failures test even with the additive error in that formula.

Suppose that for an integer \(s\ge1\) there is a function \(\phi\) on the anchors modulo s, with \(2\phi=0\), having this property. For every permitted pair u,v, every simple u,v path avoiding Z of length at most \(rL^2\) with internal B sites only inside the indicated link openings, and using no unsuppressed B edge, satisfies
\[
                 \operatorname{length}=\phi(u)+\phi(v)
                                                 \pmod s.       \tag{1}
\]
The sign test below needs only paths in K. It is important that sites of K outside J that have merely fallen out of a majority are **available** except for the explicit forbidden list. A bound on an implicit deletion count is not used.

Then
\[
                           \boxed{\quad s=O_C(p/h).\quad}        \tag{2}
\]
In particular one may have started with width only \(\gtrsim h/L^3\) in the support, and (2) still has **no** logarithmic factor. This is a geometric implication from (1). Its use in a dyadic-free minimum requires producing that rule and a return construction.

## 2. The passages used for the count

Use the whole between-anchor transits on P given by [the path claim](width_short_support.md#3-keeping-whole-passages-through-later-suppressions). They are genuine simple through passages in B. For each such transit between u and v its length l satisfies
\[
                      l\equiv\phi(u)+\phi(v)\pmod s,
                  \qquad g=s/\gcd(s,2)\mid l .                \tag{3}
\]
Indeed use (1) with that link suppressed. A station at integer distance i from u on this passage is called zero if \(g\mid i\). This is independent of the chosen end by (3). Count also both endpoints as zero. There are at most \(2l/g\) such sites on the passage, since l is positive. Over the whole retained part of P we have at most \(5p/g\) different zero sites.

For a contradiction suppose \(5p/g\) is below a sufficiently small constant times h. Almost all A are on the retained passages. After excluding zero sites a fixed positive fraction of h, say \(c_1h\), are left, and no individual link has more than \(O(r)=o(h)\) of them. Divide the links into two lists each having at least \(c_1h/3\) such terminals, using successive addition. There are \(\gtrsim_C h\) disjoint paths of K connecting the two actual terminal sets, by their original retention and Menger. In particular we are not paying a new polylogarithmic loss. Take the coefficient in the contrary assumption below half this last lower coefficient.

Discard paths meeting any of the zero sites, and those meeting Z. Also discard paths of order at least \(p^{1/2-a}\). There are fewer than \(p^{1-b}=o(h)\) of the latter by [the long-return theorem](width_ladder.md). There is a remaining path R, starting at an internal station in a passage of a link e and ending on a different link. All discards count distinct used sites on paths with endpoint disjointness.

## 3. A common exit with two genuine starts

Stop R at its first B site y outside the open link e. Neither pole of e can occur since both are zero sites. Read backwards to its last hit x of the selected transit of e before that stop. This is an internal station of e at some position i from u with \(g\nmid i\). The subpath between x and y has no further point on that transit, and every open B site on it belongs to the one link e. In particular we do not require the whole approach to lie outside the block.

If y is an anchor, retain it as the common far end. Otherwise it is an internal site of another link f in B. Take a through passage of f containing y. Such a passage exists by the central block construction. At least one of its two poles w works simultaneously with both u and v in the four-choice test suppressing e,f. If the links meet, choose the noncommon pole of f. If they do not meet, at most one of the four choices fails. Extend from y along that passage to w. In the anchor case put \(w=y\) and suppress just e.

Take separately the two sections from u or from v to x, then use the same chosen exit through y to w. Both are simple. No open site of the exit can hit the starting transit again or use the far link before y, and w is distinct from both starting anchors. Both lengths are at most \(2C_0r+p^{1/2-a}\le rL^2\) for large h. All interior B sites are in the stated openings, and every B edge used is in them. These routes miss Z because their additional portions lie in J. Subtracting the two instances of (1) gives
\[
                   2i-l\equiv\phi(u)-\phi(v)\pmod s .
\]
By (3), \(2i\equiv2\phi(u)=0\pmod s\), contrary to the choice of x. Hence \(5p/g\gtrsim_C h\) and (2) follows.

There is no use of two exits on the same cycle. The second test has its own physical route. [The controls](width_ladder_check.py) include modular position and common-end cases, with [their receipt](width_ladder_check.txt).
