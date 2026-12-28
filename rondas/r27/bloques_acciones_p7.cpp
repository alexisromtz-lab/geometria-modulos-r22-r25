#include <iostream>
#include <vector>
#include <array>
#include <unordered_map>
#include <algorithm>
#include <numeric>
#include <fstream>
#include <sstream>
#include <string>
#include <thread>
#include <atomic>
#include <cstdint>
#include <cassert>
using namespace std;
using i64 = long long;

static const int D3 = 3;
static const int MOD = 49;

struct G3 { uint16_t gexp, s, t, q1, q2; };
static G3 TC3[3][MOD];
static int POW3[3] = {1, 7, 49};

static inline i64 egcd(i64 a, i64 b, i64 &x, i64 &y) {
    i64 old_r = a, r = b, old_s = 1, s = 0, old_t = 0, t = 1;
    while (r) {
        i64 q = old_r / r;
        i64 nr = old_r - q * r; old_r = r; r = nr;
        i64 ns = old_s - q * s; old_s = s; s = ns;
        i64 nt = old_t - q * t; old_t = t; t = nt;
    }
    if (old_r < 0) { old_r = -old_r; old_s = -old_s; old_t = -old_t; }
    x = old_s; y = old_t; return old_r;
}
static void init_tables() {
    auto modN = [](int x) { int r = x % MOD; if (r < 0) r += MOD; return r; };
    for (int ae = 0; ae < 3; ae++) {
        int a = POW3[ae];
        for (int b = 0; b < MOD; b++) {
            i64 ss, tt; i64 gg = egcd(a, b, ss, tt);
            int g = (int)gg;
            int ge = 0; while (ge < 2 && POW3[ge] != g) ge++;
            if (POW3[ge] != g) { cerr << "bad gcd\n"; exit(1); }
            G3 c;
            c.gexp = (uint16_t)ge;
            c.s = (uint16_t)modN((int)ss);
            c.t = (uint16_t)modN((int)tt);
            c.q1 = (uint16_t)modN(-b / g);
            c.q2 = (uint16_t)modN(a / g);
            TC3[ae][b] = c;
        }
    }
}
static inline int msub(int a, int b) { return (a >= b) ? (a - b) : (a + MOD - b); }
static inline int mmul(int a, int b) { return (a * b) % MOD; }

static array<array<int, D3>, D3> canonical_hnf(const array<array<int, D3>, D3> &H, const array<int, 3> &vec) {
    int A[6][D3]; int nact = 0;
    for (int r = 0; r < D3; r++) {
        bool nz = false;
        for (int c = 0; c < D3; c++) {
            int v = (H[r][c] * vec[c]) % MOD;
            A[nact][c] = v; if (v) nz = true;
        }
        if (nz) nact++;
    }
    int Hout[D3][D3];
    for (int j = 0; j < D3; j++) {
        int Prow[D3] = {0, 0, 0};
        int ae = 2, a = MOD;
        bool has_pivot = false;
        for (int t = 0; t < nact; t++) {
            int b = A[t][j];
            if (b == 0) continue;
            has_pivot = true;
            if (ae == 0) {
                for (int k = j; k < D3; k++) A[t][k] = msub(A[t][k], mmul(b, Prow[k]));
                continue;
            }
            G3 c = TC3[ae][b];
            int nP[D3], nR[D3];
            for (int k = j; k < D3; k++) {
                int v1 = mmul(c.s, Prow[k]), v2 = mmul(c.t, A[t][k]);
                int sum = v1 + v2; if (sum >= MOD) sum -= MOD;
                nP[k] = sum;
                int r1 = mmul(c.q1, Prow[k]), r2 = mmul(c.q2, A[t][k]);
                int rsum = r1 + r2; if (rsum >= MOD) rsum -= MOD;
                nR[k] = rsum;
            }
            for (int k = j; k < D3; k++) { Prow[k] = nP[k]; A[t][k] = nR[k]; }
            ae = c.gexp; a = POW3[ae];
        }
        if (!has_pivot) {
            for (int c = 0; c < D3; c++) Hout[j][c] = 0;
            Hout[j][j] = MOD;
            continue;
        }
        Prow[j] = a;
        for (int c = 0; c < j; c++) Hout[j][c] = 0;
        Hout[j][j] = a;
        for (int k = j + 1; k < D3; k++) Hout[j][k] = Prow[k];
        if (a < MOD) {
            for (int r = 0; r < j; r++) {
                int x = Hout[r][j];
                if (x == 0) continue;
                if (x >= a) {
                    int q = x / a;
                    for (int c = j; c < D3; c++)
                        Hout[r][c] = msub(Hout[r][c], mmul(q, Prow[c]));
                }
            }
            if (ae > 0) {
                int qid = (MOD / a) % MOD;
                bool nz = false;
                for (int c = j + 1; c < D3; c++) {
                    int v = msub(0, mmul(qid, Prow[c]));
                    A[nact][c] = v; if (v) nz = true;
                }
                A[nact][j] = 0;
                if (nz) nact++;
            }
        }
        int w = 0;
        for (int t = 0; t < nact; t++) {
            bool nz = false;
            for (int c = j + 1; c < D3; c++) if (A[t][c] != 0) { nz = true; break; }
            if (nz) {
                if (w != t) for (int c = j + 1; c < D3; c++) A[w][c] = A[t][c];
                w++;
            }
        }
        nact = w;
    }
    array<array<int, D3>, D3> R{};
    for (int r = 0; r < D3; r++) for (int c = 0; c < D3; c++) R[r][c] = Hout[r][c];
    return R;
}

static inline uint64_t enc(const array<array<int, D3>, D3> &H) {
    uint64_t k = 0;
    for (int r = 0; r < D3; r++) for (int c = 0; c < D3; c++) k = k * 50ULL + (uint64_t)H[r][c];
    return k;
}

struct FormsHash {
    unordered_map<uint64_t, int> idx;
    vector<array<array<int, D3>, D3>> forms;
    vector<int> cls;
};

int main(int argc, char **argv) {
    if (argc < 6) {
        cerr << "usage: forms.txt classes.txt proj_elems.txt blocks_out.txt actions.bin\n";
        return 1;
    }
    init_tables();
    string forms_f = argv[1], cls_f = argv[2], elems_f = argv[3], blocks_f = argv[4], actions_f = argv[5];
    FormsHash FH;
    {
        ifstream f(forms_f);
        string line;
        while (getline(f, line)) {
            if (line.empty()) continue;
            istringstream ss(line);
            int id; ss >> id;
            array<array<int, D3>, D3> H{};
            for (int k = 0; k < 9; k++) ss >> H[k / 3][k % 3];
            while ((int)FH.forms.size() <= id) FH.forms.push_back({});
            FH.forms[id] = H;
        }
    }
    int n = (int)FH.forms.size();
    for (int i = 0; i < n; i++) FH.idx[enc(FH.forms[i])] = i;
    FH.cls.assign(n, -1);
    {
        ifstream f(cls_f);
        string line;
        while (getline(f, line)) {
            if (line.empty()) continue;
            istringstream ss(line);
            int id, cid; ss >> id >> cid;
            FH.cls[id] = cid;
        }
    }
    vector<int> units;
    for (int u = 1; u < MOD; u++) if (std::gcd(u, MOD) == 1) units.push_back(u);
    vector<array<int, 2>> proj;
    for (int u : units) for (int v : units) proj.push_back({u, v});
    assert(proj.size() == 1764);
    // compute signatures in parallel
    vector<string> sigs(n);
    vector<uint32_t> bad(n, 0);
    atomic<int> next{0};
    int nthreads = 8;
    vector<thread> ths;
    for (int t = 0; t < nthreads; t++) ths.emplace_back([&]() {
        while (true) {
            int i = next.fetch_add(1);
            if (i >= n) break;
            string s;
            s.reserve(proj.size() * 2);
            for (auto &g : proj) {
                array<int, 3> vec{1, g[0], g[1]};
                auto R = canonical_hnf(FH.forms[i], vec);
                uint64_t key = enc(R);
                auto it = FH.idx.find(key);
                if (it == FH.idx.end()) { bad[i] = 1; break; }
                int cid = FH.cls[it->second];
                s.push_back((char)(cid & 0xff));
                s.push_back((char)((cid >> 8) & 0xff));
            }
            sigs[i] = std::move(s);
        }
    });
    for (auto &t : ths) t.join();
    for (int i = 0; i < n; i++) if (bad[i]) { cerr << "missing action destination for form " << i << "\n"; return 1; }
    unordered_map<string, int> sig2g;
    vector<vector<int>> groups;
    for (int i = 0; i < n; i++) {
        auto it = sig2g.find(sigs[i]);
        if (it == sig2g.end()) {
            int gid = (int)groups.size();
            sig2g.emplace(sigs[i], gid);
            groups.push_back({i});
        } else {
            groups[it->second].push_back(i);
        }
    }
    vector<int> order(groups.size());
    iota(order.begin(), order.end(), 0);
    sort(order.begin(), order.end(), [&](int a, int b) {
        if (groups[a].size() != groups[b].size()) return groups[a].size() < groups[b].size();
        return groups[a][0] < groups[b][0];
    });
    vector<int> block_of(n, -1);
    vector<int> block_size;
    for (int newb = 0; newb < (int)order.size(); newb++) {
        int gid = order[newb];
        block_size.push_back((int)groups[gid].size());
        for (int i : groups[gid]) block_of[i] = newb;
    }
    {
        ofstream o(blocks_f);
        o << groups.size() << "\n";
        for (int b : block_size) o << b << " ";
        o << "\n";
        for (int i = 0; i < n; i++) o << block_of[i] << "\n";
    }
    // actions for probe elements
    struct Elem { string id; int u, v; };
    vector<Elem> elems;
    {
        ifstream f(elems_f);
        string line;
        while (getline(f, line)) {
            if (line.empty()) continue;
            istringstream ss(line);
            Elem e; ss >> e.id >> e.u >> e.v;
            elems.push_back(e);
        }
    }
    uint32_t ne = (uint32_t)elems.size();
    vector<uint32_t> dest((size_t)ne * n);
    for (uint32_t ei = 0; ei < ne; ei++) {
        array<int, 3> vec{1, elems[ei].u, elems[ei].v};
        atomic<int> nx{0};
        vector<thread> th;
        for (int t = 0; t < nthreads; t++) th.emplace_back([&]() {
            while (true) {
                int i = nx.fetch_add(1);
                if (i >= n) break;
                auto R = canonical_hnf(FH.forms[i], vec);
                auto it = FH.idx.find(enc(R));
                if (it == FH.idx.end()) { cerr << "probe action missing\n"; exit(1); }
                dest[(size_t)ei * n + i] = (uint32_t)it->second;
            }
        });
        for (auto &x : th) x.join();
    }
    {
        ofstream o(actions_f, ios::binary);
        uint32_t hdr[2] = {ne, (uint32_t)n};
        o.write((char *)hdr, sizeof(hdr));
        o.write((char *)dest.data(), dest.size() * sizeof(uint32_t));
    }
    cerr << "forms=" << n << " blocks=" << groups.size() << " elems=" << ne << "\n";
    return 0;
}
