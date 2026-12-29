// Independently pooled local masks for five_high_two_free.md.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <set>
#include <vector>
using namespace std;
using B = uint64_t;
using Proj = array<int, 64>;
using Masks = map<B, unsigned>;
using signature = array<unsigned, 5>;
struct Option {
  B m, less, equal;
  unsigned tags;
};
struct Local {
  vector<Option> choices;
  array<B, 16> zero;
};
Local *ls[5];
int nshort;

unsigned tags[5];
long long nodes[6], valid[6], classes[6];
map<B, vector<signature>> seen;
B tr(B m, int s) {
  B v = 0;
  for (int i = 0; i < 64; i++)
    v |= ((m >> (i ^ s)) & 1) << i;
  return v;
}
B flat(B m) {
  if (!m)
    return 0;
  int s = countr_zero(m);
  B w = 1;
  for (m &= m - 1; m; m &= m - 1) {
    int j = s ^ countr_zero(m);
    if (!(w >> j & 1)) {
      w |= tr(w, j);
      if (popcount(w) > 16)
        return ~B(0);
    }
  }
  return w;
}
static void fail(const char *what) {
  puts(what);
  exit(1);
}
map<pair<Proj, bool>, Local> memo;
Local *library(Proj p, bool flexible) {
  if (auto it = memo.find({p, flexible}); it != memo.end())
    return &it->second;
  Local L{};
  Masks labels;
  set<B> used;
  for (int t = 0; t < (flexible ? 64 : 1); t++) {
    B restricted = 0, zeros = 0;
    Proj u{};
    for (int i = 0; i < 64; i++) {
      bool b = popcount(unsigned(t & i)) & 1;
      if (b && !p[i])
        restricted |= B(1) << i;
      u[i] = p[i] ^ (b ? 15 : 0);
      if (!u[i])
        zeros |= B(1) << i;
    }
    if (!used.insert(restricted).second)
      continue;
    int size = flexible ? (t ? 4 : 3) : 5;
    unsigned index = used.size() - 1;

    L.zero[index] = zeros;
    for (int x = 0; x < (1 << (size + 2)); x++)
      if (popcount(unsigned(x)) % 2 == 0) {
        B m = 0;
        for (int i = 0; i < 64; i++)
          if (popcount(unsigned(x ^ u[i])) != 2)
            m |= B(1) << i;
        labels[m] |= 1u << index;
      }
    labels[~B(0)] |= 1u << index;
  }
  for (auto [m, allow] : labels) {
    B less = 0, equal = 0;
    for (int s = 0; s < 64; s++) {
      B shifted = tr(m, s);
      if (labels.at(shifted) != allow)
        fail("unequal labels");
      if (shifted < m)
        less |= B(1) << s;
      if (shifted == m)
        equal |= B(1) << s;
    }
    L.choices.push_back({m, less, equal, allow});
  }
  return &memo.emplace(make_pair(p, flexible), std::move(L)).first->second;
}
B selected[5];
int abscissa[64];
void accepted(B trouble) {
  auto F = flat(trouble);
  if (F == ~B(0))
    return;
  if (popcount(F) != 16)
    fail("small flat");
  if (nshort == 5)
    fail("five shifted small");
  signature id;
  for (int i = 0; i < 5; i++)
    id[i] = tags[i];
  for (auto const &older : seen[F]) {
    bool common = true;
    for (int i = 0; i < 5; i++)
      if (!(older[i] & id[i]))
        common = false;
    if (common)
      fail("second shift");
  }
  seen[F].push_back(id);
  long long mult = 1;
  for (int i = 0; i < 5; i++) {
    auto w = popcount(selected[i]);
    if (i < 5 - nshort) {
      if (w != 24)
        fail("R expectation");
    } else if (w != 16 && w != 32)
      fail("T or Q expectation");
    mult *= popcount(tags[i]);
  }
  valid[nshort] += mult;
  if (nshort == 3) {
    // Recheck all actual decorations compatible with these masks.
    for (int c0 = 0; c0 < 16; c0++)
      if (tags[2] >> c0 & 1)
        for (int c1 = 0; c1 < 16; c1++)
          if (tags[3] >> c1 & 1)
            for (int c2 = 0; c2 < 16; c2++)
              if (tags[4] >> c2 & 1) {
                bool gap = false;
                for (int c = 0; c < 64; c++)
                  if (F >> c & 1) {
                    int score = abscissa[c];
                    score += ls[2]->zero[c0] >> c & 1;
                    score += ls[3]->zero[c1] >> c & 1;
                    score += ls[4]->zero[c2] >> c & 1;
                    gap |= score < 3;
                  }
                if (!gap)
                  fail("shift sum");
              }
  }
}
void rec(int d, B equal, B none, B once, B twice, B high, B every) {
  nodes[nshort]++;
  for (auto const &o : ls[d]->choices) {
    if (o.less & equal)
      continue;
    B m = o.m;
    B t = high | (twice & m);
    if (popcount(t) > 16)
      continue;
    tags[d] = o.tags;
    selected[d] = m;
    if (d == 4) {
      if (!(every & m))
        accepted(t);
    } else if (d < 2 || popcount(t) < 6 || flat(t) != ~B(0))
      rec(d + 1, equal & o.equal, none & ~m, (once & ~m) | (none & m),
          (twice & ~m) | (once & m), t, every & m);
  }
}

int tri[4] = {0, 3, 5, 6};
int s3[6][4] = {{0, 1, 2, 3}, {0, 2, 3, 1}, {0, 3, 1, 2},
                {0, 1, 3, 2}, {0, 2, 1, 3}, {0, 3, 2, 1}};
void attempt(array<Proj, 5> Q, int k) {
  nshort = k;
  for (int c = 0; c < 64; c++) {
    int n = 0;
    for (int i = 0; i < 5; i++) {
      n += popcount(unsigned(Q[i][c])) == 2;
      if (i == 1)
        abscissa[c] = n;
    }
    if (c && n < 3)
      return;
  }
  classes[k]++;
  for (int i = 0; i < 5; i++)
    ls[i] = library(Q[i], i >= 5 - k);
  seen.clear();
  rec(0, ~B(0), ~B(0), 0, 0, 0, ~B(0));
}
void status(int k) {
  printf(
      "%d small: %lld skeletons, %lld recursion nodes, %lld weighted shifts\n",
      k, classes[k], nodes[k], valid[k]);
  fflush(stdout);
}
int main() {
  // Loop all 216 second-R identifications, without the common-end swap
  // reduction.
  array<Proj, 5> Q{};
  for (int c = 0; c < 64; c++) {
    int u = c & 3, v = (c >> 2) & 3, w = c >> 4;
    Q[0][c] = tri[u];
    Q[1][c] = tri[v];
    Q[2][c] = tri[w];
    Q[3][c] = tri[u ^ v ^ w];
    Q[4][c] = tri[u ^ s3[1][v] ^ s3[2][w]];
  }
  attempt(Q, 5);
  status(5);
  for (int x = 0; x < 216; x++) {
    int maps[3] = {x % 6, x / 6 % 6, x / 36};
    for (int c = 0; c < 64; c++) {
      Q[0][c] = Q[1][c] = 0;
      for (int j = 0; j < 3; j++) {
        int u = (c >> (2 * j)) & 3;
        Q[2 + j][c] = tri[u];
        int tr[4] = {0, 3, 1 | (4 << j), 2 | (4 << j)};
        Q[0][c] ^= tr[u];
        Q[1][c] ^= tr[s3[maps[j]][u]];
      }
    }
    attempt(Q, 3);
  }
  status(3);
  for (int sign = 1; sign <= 2; sign++)
    for (int x = 0; x < 729; x++) {
      for (int c = 0; c < 64; c++) {
        int u = c & 3, v = (c >> 2) & 3, w = c >> 4;
        Q[3][c] = tri[u];
        Q[4][c] = tri[v];
        int y = x;
        for (int i = 0; i < 3; i++) {
          int aa = y % 3 + 1, bb = (y / 3) % 3 + 1;
          y /= 9;
          Q[i][c] = tri[w ^ s3[i][u] ^ s3[(sign * i) % 3][v]] ^
                    ((u && u != aa) ? 15 : 0) ^ ((v && v != bb) ? 23 : 0);
        }
      }
      attempt(Q, 2);
    }
  status(2);
}
