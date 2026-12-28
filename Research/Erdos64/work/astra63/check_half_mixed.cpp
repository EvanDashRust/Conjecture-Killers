// Exhaustive side closure and literal recovery for half_mixed.md.
// C++20. No result uses a depth or size cutoff. Any resource guard aborts.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>
using namespace std;
int D, G, R, goal;
// m[j] is the largest capped leg count with exactly j direct seven-site paths.
struct MaxLegs {
  int m[3] = {-1, -1, -1};
  bool smaller(const MaxLegs &y) const {
    for (int i = 0; i < 3; i++)
      if (m[i] > y.m[i])
        return false;
    return true;
  }
  // Offer a disjoint union, with a possible new path at the edge.
  bool merge(const MaxLegs &x, const MaxLegs &y, int steps = 0, int legs = 0) {
    for (int i = 0; i < 3; i++)
      if (x.m[i] >= 0)
        for (int j = 0; j < 3; j++)
          if (y.m[j] >= 0) {
            int u = i + j + steps, v = min(3, x.m[i] + y.m[j] + legs);
            if (u + max(0, v - 1) > G)
              return false;
            m[u] = max(m[u], v);
          }
    return true;
  }
};
// A path crossing a tree edge is either a length-two leg or a length-six direct
// path. skip is temporary and excludes the current root while attaching
// children.
struct Cut {
  MaxLegs in, skip, free[6], own[2];
  bool smaller(const Cut &y) const {
    if (!in.smaller(y.in))
      return false;
    for (int i = 0; i < 6; i++)
      if (!free[i].smaller(y.free[i]))
        return false;
    for (int i = 0; i < 2; i++)
      if (!own[i].smaller(y.own[i]))
        return false;
    return true;
  }
  bool attach(const Cut &a, const Cut &b, bool close = false) {
    if (!in.merge(a.in, b.in))
      return false;
    for (int i = 0; i < 6; i++)
      if (!in.merge(a.free[i], b.free[5 - i], 1))
        return false;
    for (int i = 0; i < 2; i++) {
      if (!in.merge(a.own[i], b.free[1 - i], 0, 1))
        return false;
      if (!in.merge(a.free[i], b.own[1 - i], 0, 1))
        return false;
    }
    if (!close) {
      skip.merge(a.skip, b.in);
      for (int i = 0; i < 6; i++) {
        free[i].merge(a.free[i], b.in);
        if (i)
          free[i].merge(b.free[i - 1], a.skip);
      }
      for (int i = 0; i < 2; i++) {
        own[i].merge(a.own[i], b.in);
        if (i)
          own[i].merge(b.own[i - 1], a.skip);
      }
    }
    return true;
  }
};
// The four prices are 0,6,9,12. a and b store packet increments
// when a sibling or parent endpoint respectively has that price.
struct Type {
  Cut cut;
  int zero = 0, dual = 0, lost = 0;
  int owner = 0, q = 0, qf = 0;
  int va = 0, aa = 0, dd = 0, events = 0;
  int a[3][4]{}, b[3][4]{}, p[3]{}, gain[3]{};
};
struct Row : Type {
  int t[3]{}, id = 0;
  string word;
};
bool meet(int x, int y, int d) {
  for (int j = 0; j <= d; j++)
    if (x >> j & 1 && y >> (d - j) & 1)
      return true;
  return false;
}
// One transition at the root of a side with one parent outside.
bool transition(Row &w, char c, const Row *x, const Row *y, int loss) {
  bool z = c == 'Z', f = c == 'A' || c == 'D', h = c == 'V' || c == 'D';
  w.zero = z;
  w.dual = c == 'D';
  w.lost = loss;
  int qm = 0;
  w.va = c == 'V';
  w.aa = c == 'A';
  w.dd = c == 'D';
  w.owner = h;
  w.qf = G == 2 && !z && c != 'X';
  w.cut.in.m[0] = 0;
  w.cut.skip.m[0] = 0;
  if (f)
    w.cut.free[0].m[0] = 0;
  if (h)
    w.cut.own[0].m[0] = 0;
  for (auto s : {x, y})
    if (s) {
      w.dual += s->dual;
      w.lost += s->lost;
      w.zero |= s->zero;
      if (w.lost > 2 * R || w.dual > D)
        return false;

      if (meet(w.owner, s->owner, 1) || meet(w.owner, s->owner, 5))
        return false;
      w.events |= s->events;
      if ((D == 2 && G <= 1) || (D >= 1 && !G)) {
        if (meet(w.va, s->dd, 3) || meet(w.dd, s->va, 3))
          w.events |= 1;
        if (meet(w.va, s->aa, 3) || meet(w.aa, s->va, 3))
          w.events |= 2;
        if ((G <= 1 && D == 2 && w.events == 3) ||
            (!G && (w.events & (D == 2 ? 3 : 2))))
          return false;
        w.va |= (s->va << 1) & 15;
        w.aa |= (s->aa << 1) & 15;
        w.dd |= (s->dd << 1) & 15;
      }
      w.owner |= (s->owner << 1) & 63;
      Cut tmp;
      if (!tmp.attach(w.cut, s->cut))
        return false;
      w.cut = tmp;
      if (meet(w.qf, s->qf, 5))
        qm = 1;
      w.q += s->q;
      w.qf |= (s->qf << 1) & 63;
    }
  if (w.lost > 2 * R || w.dual > D)
    return false;
  w.q += qm;
  if (w.q > G + 2)
    return false;
  if (qm)
    w.qf = 0;
  // Restrict to packets on two or three neighbors. Pair prices use
  // the product bound, and on three neighbors the linear bound suffices.
  const int prices[] = {0, 6, 9, 12};
  for (int i = 0; i < 3; i++) {
    int p = z                    ? 0
            : c == 'X'           ? (!x && !loss ? 2 : 1)
            : c == 'V' && i      ? (!x && !loss ? 1 : 0)
            : c == 'D' && i == 2 ? 0
                                 : 3;
    int avail = 0, gain = 0, sum = 0;
    for (auto s : {x, y})
      if (s) {
        avail += s->a[i][3];
        sum += s->t[i];
        gain = max(gain, s->b[i][p]);
      }
    if (y)
      gain = max(gain, x->a[i][y->p[i]] - y->gain[i]);
    w.p[i] = p;
    w.gain[i] = gain;
    for (int j = 0; j < 4; j++) {
      int a = 0;
      for (auto s : {x, y})
        if (s)
          a = max(a, s->a[i][j]);
      w.a[i][j] = max(0, prices[p] * prices[j] / 12 - gain);
      w.b[i][j] = max(0, max(a, avail - 12 + prices[j]) - gain);
    }
    w.t[i] = gain + sum + (z ? 8 : c == 'X' ? 1 : -4);
  }
  return w.t[0] < goal + 8 + 4 * R;
}
long long tries = 0;
int serial = 0;
using List = vector<Row>;
// Componentwise comparison of the boundary payoffs and all supported exposures.
bool weaker(const Row &a, const Row &b) {
  if ((a.events & ~b.events) || (a.aa & ~b.aa) || (a.va & ~b.va) ||
      (a.dd & ~b.dd))
    return false;
  if (a.zero < b.zero || a.lost != b.lost || a.dual != b.dual || a.q > b.q ||
      (a.owner & ~b.owner))
    return false;
  if (!a.cut.smaller(b.cut))
    return false;
  if (a.q == b.q && (a.qf & ~b.qf))
    return false;

  for (int j = 0; j < (D == 2 ? 3 : 2); j++)
    for (int k = 0; k < 4; k++)
      if (a.t[j] + a.a[j][k] > b.t[j] + b.a[j][k] ||
          a.t[j] + a.b[j][k] > b.t[j] + b.b[j][k])
        return false;
  return true;
}
bool keepWorst(List &v, Row w) {
  for (auto &t : v)
    if (weaker(t, w))
      return false;
  erase_if(v, [&](auto &t) { return weaker(w, t); });
  w.id = ++serial;
  v.push_back(w);
  return true;
}

bool open_ok(const Row &w) {
  // Contexts (t,a,b) for the opposite rooted subtree in the linear retained
  // test.
  static constexpr int T[][3] = {
      {-2, 12, 0}, {-1, 0, 0},  {1, 12, -6}, {2, 12, -12}, {3, 6, -6},
      {4, 0, -6},  {5, 6, -12}, {6, 0, -12}, {-8, 12, 0},  {-4, 12, -12},
      {-3, 6, 0},  {-1, 0, -6}, {0, 0, -12}};
  for (int i = 0; i < (w.zero ? 13 : 8); i++) {
    auto [t, a, b] = T[i];
    int fee = max({0, w.a[0][3] + b, w.b[0][3] + a - 12});
    if (w.t[0] + 3 * w.lost + t + fee < goal + 6 * R)
      return true;
  }
  return false;
}
// Join two disjoint rooted sides by the edge between their roots.
// This tests necessary conditions for a failure.
bool possible(const Row &a, const Row &b) {
  if (a.dual + b.dual != D || a.lost + b.lost != 2 * R || !(a.zero || b.zero))
    return false;
  if (a.t[0] + b.t[0] >= goal ||
      a.t[0] + b.t[0] + a.t[1] + b.t[1] + 24 >= 2 * goal)
    return false;
  if (D == 2 && a.t[0] + b.t[0] + a.t[2] + b.t[2] + 36 >= 2 * goal)
    return false;
  if (a.q + b.q > G + 2)
    return false;
  if (meet(a.owner, b.owner, 1) || meet(a.owner, b.owner, 5))
    return false;
  if ((D == 2 && G <= 1) || (D >= 1 && !G)) {
    int mask = a.events | b.events;
    if (meet(a.va, b.dd, 3) || meet(a.dd, b.va, 3))
      mask |= 1;
    if (meet(a.va, b.aa, 3) || meet(a.aa, b.va, 3))
      mask |= 2;
    if ((D == 2 && mask == 3) || (!G && (mask & (D == 2 ? 3 : 2))))
      return false;
  }
  if (a.q + b.q + meet(a.qf, b.qf, 5) > G + 2)
    return false;
  Cut both;
  if (!both.attach(a.cut, b.cut, true))
    return false;
  int v[3]{};
  for (int i = 0; i < (D == 2 ? 3 : 2); i++)
    v[i] = a.t[i] + b.t[i] +
           max({0, a.b[i][b.p[i]] - b.gain[i], b.b[i][a.p[i]] - a.gain[i]});
  int drop = D == 2 ? max(v[1], v[2] + 12) : v[1];
  int keep = max(v[0], drop);
  return keep < goal && keep + drop + 24 < 2 * goal;
}

// The queues keep a lower cover for each dual count. A discarded
// row is unnecessary as a context, not necessarily as a final example.
List tbl[3];
void append(char c, const Row *x = nullptr, const Row *y = nullptr,
            int loss = 0) {
  Row w;
  tries++;
  if (!transition(w, c, x, y, loss) || !open_ok(w))
    return;

  keepWorst(tbl[w.dual], w);
}
int main(int argc, char **argv) {
  if (argc != 4)
    throw runtime_error("Expected d g rank");
  D = atoi(argv[1]);
  G = atoi(argv[2]);
  R = atoi(argv[3]);
  goal = 5 * D - 2 - 4 * G - 6 * R;
  if (D < 1 || D > 2 || G < 0 || G > 2 || R < 0 || R > 1 || 5 * D <= 4 * G ||
      4 * G + 10 * R >= 5 * D + 6)
    throw runtime_error("Not one of the eight required cases");
  cout << "D G R " << D << " " << G << " " << R << " threshold " << goal
       << endl;
  for (char c : string("AVXD"))
    append(c);
  if (R) {
    for (char c : string("AVX"))
      append(c, nullptr, nullptr, 1);
    append('Z', nullptr, nullptr, 2);
  }
  int old = 0;
  // Process every surviving side with its unary continuations and
  // every unordered pair with the later insertion number new to this round.
  while (serial != old) {
    List now;
    for (auto &t : tbl)
      for (auto &k : t)
        now.push_back(k);

    int endstep = serial;
    for (auto const &a : now)
      if (a.id > old) {
        for (char c : string("AVX"))
          append(c, &a);
        if (R)
          append('Z', &a, nullptr, 1);
        for (auto const &b : now)
          if (b.id <= a.id && a.lost + b.lost <= 2 * R &&
              a.dual + b.dual <= D && a.t[0] + b.t[0] < goal + 4 * R)
            append('Z', &a, &b);
      }
    old = endstep;
    if (serial > 2000000)
      abort();
  }

  cout << "transitions " << tries << " accepted " << serial << endl;
  List left[3], v;
  for (int j = 0; j <= D; j++) {
    for (auto &a : tbl[j]) {
      for (auto &b : tbl[D - j])
        if (possible(a, b)) {
          left[j].push_back(a);
          break;
        }
    }
    cout << "mode " << j << " keep " << left[j].size() << "/" << tbl[j].size()
         << endl;
  }
  int nend = 0;
  // Retest all literal sides against a covering context.
  auto literal = [&](char c, const Row *x = nullptr, const Row *y = nullptr,
                     int loss = 0) {
    Row w;
    if (!transition(w, c, x, y, loss) || w.dual >= D)
      return;
    for (auto &b : left[D - w.dual])
      if (possible(w, b)) {
        w.word = string(1, c) + string(loss, '~') +
                 (x ? "[" + x->word + "]" : "") +
                 (y ? "[" + y->word + "]" : "");
        v.push_back(w);
        return;
      }
  };
  for (char c : string("AVXD"))
    literal(c);
  if (R) {
    for (char c : string("AVX"))
      literal(c, nullptr, nullptr, 1);
    literal('Z', nullptr, nullptr, 2);
  }
  Row leaf;
  if (!transition(leaf, 'D', nullptr, nullptr, 0))
    abort();
  for (size_t pos = 0; pos < v.size(); pos++) {
    Row a = v[pos];
    if (possible(a, leaf))
      cout << "literal " << a.word << endl, nend++;
    for (char c : string("AVX"))
      literal(c, &a);
    if (R)
      literal('Z', &a, nullptr, 1);
    for (size_t i = 0; i <= pos; i++) {
      auto b = v[i];
      if (a.dual + b.dual < D && a.lost + b.lost <= 2 * R &&
          a.t[0] + b.t[0] < goal + 4 * R)
        literal('Z', &a, &b);
    }
    if (v.size() > 20000)
      abort();
  }
  cout << "sides " << v.size() << " examples " << nend << endl;
}
