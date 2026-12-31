# Normalizing terminal lengths by the two degree parities

31 December 2026 UTC. A family of sufficient conditions at the [first rounded-demand comparison](rounded_demand.md), with finite tests. The all-order profile assertion is an open problem. In particular the arguments below do not promote the finite search to an unrestricted proof.

## 1. Four simple certificates

For a connected simple graph H with two distinct sites, let \(A\) be its set of lengths of simple paths between them and k the number of those sites of odd degree, measured in H. Put
\[
                             X=A-k.
\]
A profile passes if X has at least one of these properties.

1. It contains a nonpositive integer.
2. It contains an interval \([a,2a]\) for a positive integer a.
3. It contains \(F=\{1,4,5,6\}\).
4. It contains \(J=\{3,4,5\}\cup[9,14]\).

These are inclusions of integer sets. The two exceptional tests are deliberately weaker than the complete menus in the sampled graphs. At the [755 sampled profiles](tight_profiles.md), 19 miss both of the first two tests, but all 19 pass one of the last two.

**Addition lemma.** Suppose two profiles \((A,k),(B,l)\) pass, \(s\ge0\) is an integer and \(h=k+l+s\le2\). If \(s=0\), assume that A and B do not both contain one. Then \(A+B+s\) contains a power of two of size at least four.

Indeed \(X+Y+h=A+B+s\) for \(Y=B-l\). When A and B arise from disjoint pieces linked by two identifications, two single edges or one of each, s counts the single edges. One actual path in each piece lifts the sum to one simple cycle. The proof only needs the two individual passages on this one cycle. It imposes no requirement of compatibility among the *unused* prices.

Here is the arithmetic. An interval \([L,2L-2]\) for \(L\ge3\) reaches a dyadic, by rounding L up to the next power. Suppose X contains a nonpositive integer i. It can only be \(-1\) or zero. The translated cost \(i+h\) is one or two. At one the corresponding actual A price is one, and s and l must be zero. Thus B does not contain one. Both profiles cannot use nonpositive integers, as the two actual paths plus s would total at most two, contrary to the hypothesis on direct edges. A full interval in Y therefore works, since its start after translation is at least three. With F or J the translation by two takes six or fourteen to a dyadic. At one only J can occur and it contains three.

For two positive full intervals the sum after translation begins at \(L=a+b+h\ge3\) by the same direct-edge condition and reaches \(2L-h\). If one side is \([a,2a]\) and the other F, the sums before translation include
\[
                    [a+1,2a+1]\ \cup\ [a+4,2a+6].
\]
These join for \(a\ge2\). At \(a=1\), h is one or two and four is attained. With J the two intervals are instead
\[
                    [a+3,2a+5]\ \cup\ [a+9,2a+14].
\]
They join for \(a\ge3\), and at one or two the first interval already hits four or eight after the shift. Finally \(F+F\) contains 6,7,8, \(F+J\) contains 6,7,8 and \(J+J\) contains 6,7,8. For the first of these statements, \(6=1+5,\ 7=1+6,\ 8=4+4\). This proves the lemma.

## 2. Consequences for a least failure

Use \(c(H)=2|V|-|E|-o/2\), with o the number of odd sites. Suppose P is the smallest order at least three where a dyadic-free graph has \(c\le2\), and take a smallest-size such graph G there. The following conclusions use only this comparison.

* At each bivalent v, \(G-v\) is 2-connected, has c equal to three, and its two old neighbors both have even degree there. **This pair must fail all four tests.** In fact it has no length \(D-2\). One can also apply §1 to this graph and the three-site path with its two ends as terminals, which has k equal to two and passes the first test.
* At any two-site cut each partition into two shores gives two graphs of value three and at most one direct edge. Each contact is odd on at most one side. Hence \(k+l\le2\) and the lemma shows that at least one side fails. This does not require guessing a common dyadic beforehand.
* For a cut consisting of two disjoint edges, retaining the respective endpoints as contacts on the two sides gives \(c_1=c_2=3\), all four ends even **on their own sides**. Indeed restoring the edges saves at most four total on the two c-values, equality requiring four even incidences. This assertion assumes both sides have order at least three. The addition lemma now requires one failed profile at \(s=2\).

Whenever a connected graph of value three and smaller order has a cycle, it consists of one 2-connected cyclic block of value three, possibly with leaves at distinct sites even in the block, by [the tight-graph lemma](rounded_demand.md#3-a-family-of-tight-smaller-graphs). A side in one of the last two bullets can have leaves only at contacts. If a contact is a leaf and the other contact is its neighbor, the direct passage gives a nonpositive normalized price. Otherwise replace each leaf contact by its neighbor in the block. The two resulting contacts are distinct, and both the actual through lengths and the odd-contact count have increased by exactly the number of these leaves in passing from the block to the shore. Thus **the normalized menu is unchanged**. An acyclic shore can only be a path, and c equal to three makes it a path of length two. It passes.

Consequently it would suffice to prove the four-way alternative on 2-connected dyadic-free graphs of value three with no smaller rounded violation. It even suffices to do so for two even sites. No ordinary order minimum need coincide with P.

## 3. Finite comparison

The [separate graph generation](demand_tests/tight_enumerate.c) through order 18 found 46 isomorphism classes of 2-connected dyadic-free graphs with \(c\le3\), all at equality three. All 4,891 unordered choices of two terminals passed. In order of first applicable test, the counts were 1,677, 3,196, 18 and zero. Thus **\(P\ge20\)** if P is finite. Indeed \(G-v\) in §2 would give a failing pair at order \(P-1\). This floor is only for the auxiliary comparison. No stronger floor for an actual minimum-degree-three counterexample is being inferred.

To reproduce the [log](demand_tests/tight_enumerate.txt), use nauty geng 2.9.3 and a 32-bit setword. An example build from a configured nauty source directory uses the following flags and files, with the new C source put alongside them.

~~~sh
cc -O3 -DWORDSIZE=32 -DPREPRUNE=creditprune -DOUTPROC=reporttight \
  -o tight_geng tight_enumerate.c geng.c nauty.c nautil.c naugraph.c \
  schreier.c naurng.c gtools.c gutil1.c gutil2.c
for n in $(seq 3 18)
do
    m=$(( (3*n-2)/2 ))
    ./tight_geng -Cfd2 "$n" "$m:0"
done
~~~

The recorded computation used Zig 0.14.1 as C driver under Windows, with the executable path shortened in the log. No failure records were emitted. The undirected graph generator requires biconnectivity, forbids squares and requires minimum degree two. At value three there are at least three bivalents, so \(m\ge(3n-3)/2\). At value two at least two are bivalent and \(m\ge(3n-2)/2\). At lower values even \(o\le n\) suffices. The requested integer floor in the code is therefore safe in all cases.

After each augmentation the filter forbids a new cycle of length 8 or 16 through the new site by checking all paths of length 6 or 14 between two of its neighbors off that site. Older forbidden cycles were excluded in earlier steps. The demand test is used at **final order only**. At completed graphs a traversal from each site computes all actual simple path lengths. A bit is entered on each visit and continuations never revisit a used site. The integer mask and supported maximum order of 31 keep the shifts and index operations bounded. Rebuilding at larger orders would require further forbidden-length checks.

The [short checker](check_normalized_profiles.py) and [receipt](check_normalized_profiles.txt) test the price arithmetic, the previous sampled profiles and consistency of the completed log. The earlier [profile checker](check_tight_profiles.py) reconstructs that sampled library from graphs. Neither checker independently enumerates the new 2-connected graphs. The finite classification is computer-assisted and is distinct from the unrestricted addition lemma.
