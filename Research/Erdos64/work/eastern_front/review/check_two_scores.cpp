// Finite inductive tables for TwoScores.md. C++20, standard library only.
// Derived from the virtual-zero states in ../incidence/check_virtual.cpp.
// The all-marked seven-path bound was suggested by the projection researcher.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;

namespace {
enum Color { Blank, Free, Other };
constexpr int none = -100000000;
constexpr int maxA = 22;

struct State {
    int f = 0, o = 0;   // distances 0..5 to exposed free or owner-only marks
    int marked = 0, gain = 0, star = 0;
    int bonus = 0;      // best gain for adding a dual leaf in an ordinary packet

    int key() const {
        return f | (o<<6) | (marked<<12) | (gain<<13) | (star<<14) | (bonus<<15);
    }
};

bool across(int a, int b) {
    for (int i = 0; i <= 4; ++i)
        if ((a & (1<<i)) && (b & (1<<(4-i)))) return true;
    return false;
}

bool parent(State& s, Color c, const State& a, const State& b) {
    int F = a.f | b.f, O = a.o | b.o;
    if (((a.o & b.o) & 1) || across(a.o,b.o) ||
        (c == Other && (O & 34))) return false;
    bool triple = ((a.f|a.o) & (b.f|b.o) & 1) ||
                  (c != Blank && ((F|O) & 2));
    bool seven = across(a.f,b.f) || (c == Free && (F & 32));
    bool star = c != Blank && (a.star || b.star);
    s.marked = c != Blank;
    s.gain = triple || seven || star;
    s.star = c == Blank && a.marked && b.marked && s.gain+a.gain+b.gain == 1;
    s.f = s.gain ? 0 : ((F<<1)|(c == Free)) & 63;
    s.o = s.gain ? 0 : ((O<<1)|(c == Other)) & 63;
    s.bonus = 0;
    if (a.marked) s.bonus = max(s.bonus, 2-s.gain-a.gain);
    if (b.marked) s.bonus = max(s.bonus, 2-s.gain-b.gain);
    if (a.marked && b.marked)
        s.bonus = max(s.bonus, 3-s.gain-a.gain-b.gain);
    return true;
}

struct Transition { int a, b, to; };

struct Automaton {
    // State zero is an absent subtree. A genuine blank leaf is separate.
    vector<State> state{State{}};
    array<int,1<<17> id{};
    vector<Transition> blank;
    vector<array<int,3>> unary;
    vector<vector<int>> binary;

    int make(Color c, int i, int j) {
        State s;
        if (!parent(s,c,state.at(i),state.at(j))) return -1;
        int& v = id.at(s.key());
        if (!v) {
            v = (int)state.size();
            state.push_back(s);
        }
        return v;
    }

    Automaton() {
        // Discover the transition system. The bound in the loop grows.
        for (int i=0; i<(int)state.size(); ++i) {
            unary.push_back({-1, make(Free,i,0), make(Other,i,0)});
            binary.emplace_back();
            for (int j=0; j<=i; ++j) {
                int k = make(Blank,i,j);
                binary.back().push_back(k);
                if (k>=0) blank.push_back({i,j,k});
            }
        }
        if (state.size()!=unary.size() || state.size()!=binary.size())
            throw logic_error("automaton incomplete");
    }

    int join(int i, int j) const {
        if (i<j) swap(i,j);
        return binary.at(i).at(j);
    }
};

void require(bool test, const char *why) {
    if (!test) throw logic_error(why);
}

struct ExactTable {
    const Automaton& h;
    vector<vector<int>> bound;
    long long checks=0;
    ExactTable(const Automaton& a) : h(a), bound(maxA+1,vector<int>(a.state.size(),none)) {
        bound[0][0] = 0;
    }
    bool put(int A, int to, int score, bool verify) {
        int& value = bound[A][to];
        if (verify) {
            ++checks;
            require(value>=score,"exact tree induction step");
        }
        if (value>=score) return false;
        require(score<500 && score>-5000, "unexpected exact score");
        value=score;
        return true;
    }
    void pass(int A,bool verify) {
        for (auto [i,j,k] : h.blank) {
            int delta = -13-24*h.state[k].gain;
            // Both assignments of blank counts to the unordered pair.
            for (int B=0; B<A; ++B) {
                int x=bound[B][i], y=bound[A-1-B][j];
                if (x!=none && y!=none) put(A,k,x+y+delta,verify);
            }
        }
        bool changed;
        do {
            changed=false;
            for(int i=0;i<(int)h.state.size();++i) if(bound[A][i]!=none) {
                for(Color col : {Free, Other}) {
                    int k=h.unary[i][col];
                    if(k>=0)
                        changed |= put(A,k,bound[A][i]+8-24*h.state[k].gain,verify);
                }
            }
        } while(changed);
    }

    void run() {
        for(int a=0;a<=maxA;++a) pass(a,false);
        for(int a=0;a<=maxA;++a) pass(a,true);
        cout << "bounded blank count, checks " << checks << '\n';
        cout << "blanks normal dual\n";
        for(int a=1;a<=maxA;++a) {
            int best=none,bonus=none;
            for(int i=1;i<(int)h.state.size();++i) {
                int val=bound[a][i];
                if(val==none) continue;
                best=max(best,val);
                const auto& s=h.state[i];
                if(s.o & 34) continue; // dual root meets the owner
                int gain=max(s.bonus,h.state[h.unary[i][Free]].gain);
                bonus=max(bonus,val+8-24*gain);
            }
            cout<<a<<' '<<best<<' '<<bonus<<'\n';
            require(best <= (a%2 ? 20 : 22), "bounded blank count");
            if(a<=18) require(bonus<=15, "dual bound");
            if(a==4) require(bonus<=4, "four-blank dual bound");
        }
    }
};

struct Entry { int i, blanks, owners; };
struct ClosedTable {
    const Automaton& h;
    bool mono;
    vector<Entry> active;
    vector<int> bound;
    long long checks=0;

    int key(Entry e) const {
        return (e.blanks*3+e.owners)*int(h.state.size())+e.i;
    }

    ClosedTable(const Automaton& a,bool mono) :
       h(a),mono(mono),bound(21*a.state.size(),none) {
        active.push_back({0,0,0});
        bound[0]=0;
    }
    bool step(int i,int j,Color color,bool verify) {
        Entry a=active[i],b=active[j];
        int k=(color==Blank ? h.join(a.i,b.i) : h.unary[a.i][color]);
        if(k<0) return false;
        int marks=a.owners+b.owners+(color==Other);
        if(marks>2) return false;
        int A=mono ? 0 : min(6, a.blanks+b.blanks+(color==Blank));
        Entry c{k,A,marks};
        int score=bound[key(a)]+bound[key(b)]+
            (color==Blank ? (mono ? -9 : -13) : 8)-24*h.state[k].gain;
        int& value=bound.at(key(c));
        if(verify) {
            ++checks;
            require(value>=score,"unbounded tree induction step");
        }
        if(value>=score)return false;
        require(score<500 && score>-5000, "unexpected closure score");
        if(value==none)active.push_back(c);
        value=score;
        return true;
    }
    bool pass(bool verify) {
        bool change=false;
        int n=int(active.size());
        for(int i=0;i<n;++i) {
            change |= step(i,0,Free,verify);
            if(!mono)change |= step(i,0,Other,verify);
            for(int j=0;j<=i;++j)change |= step(i,j,Blank,verify);
        }
        return change;
    }

    void run() {
        while(pass(false)) {}
        pass(true);
        array<int,7> best;
        best.fill(none);
        for(auto e:active)best[e.blanks]=max(best[e.blanks],bound.at(key(e)));
        cout<<(mono ? "all marked ends" : "at most two owner-only marks")
            <<", states "<<active.size()-1<<", checks "<<checks<<"\nmaxima";
        for(int i=0;i<=(mono?0:6);++i)cout<<' '<<best[i];
        cout<<'\n';
        if(mono)require(best[0]<=16,"all-marked path estimate");
        else {
            for(int i=1;i<=3;++i)require(best[i]<=3*i,"one to three blanks");
            require(best[4]<=12,"four blanks");
            require(best[5]<=7,"five blanks");
            require(best[6]<=2,"at least six blanks");
        }
    }
};
}

int main() {
    Automaton t;
    cout<<"states "<<t.state.size()-1<<", blank transitions "<<t.blank.size()<<'\n';
    ExactTable(t).run();
    ClosedTable(t,true).run();
    ClosedTable(t,false).run();
}

