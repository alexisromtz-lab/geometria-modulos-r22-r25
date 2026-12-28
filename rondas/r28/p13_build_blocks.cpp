#include <vector>
#include <thread>
#include <atomic>
#include <chrono>
#include <algorithm>
#include <numeric>
#include <map>
#include <fstream>
#include <iostream>
#include <cstring>
#include <cstdint>
#include <string>
#include <cmath>
#include <mutex>
using namespace std;
using u64 = uint64_t; using u8 = uint8_t; using i32 = int32_t;

int main(int argc, char** argv) {
    int threads = argc > 1 ? atoi(argv[1]) : 6;
    const int n = 95895, phi = 156;
    vector<i32> act1(n), act2(n); vector<u8> cid(n);
    { ifstream f("p13_act1.bin", ios::binary); if (!f) { cerr << "no act1\n"; return 1; } f.read((char*)act1.data(), (size_t)n*4); }
    { ifstream f("p13_act2.bin", ios::binary); f.read((char*)act2.data(), (size_t)n*4); }
    { ifstream f("p13_cid.bin", ios::binary); f.read((char*)cid.data(), (size_t)n); }
    auto t0 = chrono::steady_clock::now();
    vector<i32> P1((size_t)phi*n), P2((size_t)phi*n);
    for (int i = 0; i < n; i++) { P1[i] = i; P2[i] = i; }
    for (int a = 1; a < phi; a++) {
        i32* cur = &P1[(size_t)a*n]; i32* prev = &P1[(size_t)(a-1)*n];
        for (int i = 0; i < n; i++) cur[i] = act1[prev[i]];
        i32* c2 = &P2[(size_t)a*n]; i32* p2 = &P2[(size_t)(a-1)*n];
        for (int i = 0; i < n; i++) c2[i] = act2[p2[i]];
    }
    // sanity: commute generators, P1[phi-1] has order phi
    for (int i = 0; i < 1000; i++) {
        int j1 = act1[act2[i]], j2 = act2[act1[i]];
        if (j1 != j2) { cerr << "generators do not commute at " << i << "\n"; return 1; }
    }
    auto t1 = chrono::steady_clock::now();
    cerr << "tables " << chrono::duration<double>(t1-t0).count() << "s\n";
    const u64 C = 0x9E3779B185EBCA87ULL;
    u64 Cphi = 1; for (int k = 0; k < phi; k++) Cphi *= C;
    vector<u64> wA(phi);
    wA[phi-1] = 1; for (int A = phi-2; A >= 0; A--) wA[A] = wA[A+1] * Cphi;
    // parallel over A, thread-local accumulation
    vector<u64> h(n, 0);
    atomic<int> nextA{0};
    vector<thread> ths;
    mutex mu;
    for (int t = 0; t < threads; t++) ths.emplace_back([&]() {
        vector<u64> hloc(n, 0), bh(n);
        vector<u8> QA(n);
        while (true) {
            int A = nextA.fetch_add(1);
            if (A >= phi) break;
            const i32* p1 = &P1[(size_t)A*n];
            for (int i = 0; i < n; i++) QA[i] = cid[p1[i]];
            fill(bh.begin(), bh.end(), 0);
            for (int B = 0; B < phi; B++) {
                const i32* p2 = &P2[(size_t)B*n];
                for (int i = 0; i < n; i++) bh[i] = bh[i] * C + (u64)QA[p2[i]] + 1ULL;
            }
            u64 w = wA[A];
            for (int i = 0; i < n; i++) hloc[i] += bh[i] * w;
        }
        lock_guard<mutex> lk(mu);
        for (int i = 0; i < n; i++) h[i] += hloc[i];
    });
    for (auto& t : ths) t.join();
    auto t2 = chrono::steady_clock::now();
    cerr << "hash " << chrono::duration<double>(t2-t1).count() << "s\n";
    vector<int> order(n); iota(order.begin(), order.end(), 0);
    sort(order.begin(), order.end(), [&](int a, int b) { if (h[a] != h[b]) return h[a] < h[b]; return a < b; });
    auto exact_row = [&](int idx, vector<u8>& row) {
        row.resize((size_t)phi*phi);
        for (int A = 0; A < phi; A++) {
            const i32* p1 = &P1[(size_t)A*n];
            int base = A*phi;
            for (int B = 0; B < phi; B++) {
                const i32* p2 = &P2[(size_t)B*n];
                row[base+B] = cid[p1[p2[idx]]];
            }
        }
    };
    vector<int> block_of(n, -1);
    int nb = 0;
    size_t pos = 0;
    vector<u8> row;
    size_t multi_forms = 0;
    while (pos < (size_t)n) {
        size_t end = pos + 1;
        while (end < (size_t)n && h[order[end]] == h[order[pos]]) end++;
        if (end - pos == 1) {
            block_of[order[pos]] = nb++;
        } else {
            multi_forms += end - pos;
            map<vector<u8>, int> loc;
            for (size_t k = pos; k < end; k++) {
                int idx = order[k];
                exact_row(idx, row);
                auto it = loc.find(row);
                if (it == loc.end()) {
                    int bid = nb++;
                    loc.emplace(row, bid);
                    block_of[idx] = bid;
                } else {
                    block_of[idx] = it->second;
                }
            }
        }
        pos = end;
    }
    vector<int> block_sizes(nb, 0);
    for (int i = 0; i < n; i++) { if (block_of[i] < 0) { cerr << "unassigned\n"; return 1; } block_sizes[block_of[i]]++; }
    auto t3 = chrono::steady_clock::now();
    map<int,int> sz; for (int s : block_sizes) sz[s]++;
    cerr << "blocks " << nb << " multi_forms " << multi_forms << " sizes:";
    for (auto& kv : sz) cerr << " " << kv.first << ":" << kv.second;
    cerr << "  verifyDT " << chrono::duration<double>(t3-t2).count() << "s\n";
    { ofstream of("p13_block_of.bin", ios::binary); of.write((char*)block_of.data(), (size_t)n*4); }
    { ofstream of("p13_block_sizes.txt"); for (int s : block_sizes) of << s << "\n"; }
    { ofstream of("p13_blocks.txt"); of << nb << "\n"; for (int s : block_sizes) of << s << " "; of << "\n"; for (int i = 0; i < n; i++) of << block_of[i] << "\n"; }
    cout << nb << "\n";
    return 0;
}
