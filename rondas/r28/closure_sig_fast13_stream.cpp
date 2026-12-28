#include <iostream>
#include <vector>
#include <array>
#include <unordered_map>
#include <algorithm>
#include <chrono>
#include <iomanip>
#include <cstdint>
#include <cstdlib>
#include <string>
#include <thread>
#include <atomic>
#include <fstream>
#include <sstream>
#include <mutex>
#include <cstring>
#include <map>
using namespace std;
using i64=long long; using i128=__int128_t;
static const int D=5;
static int P, E, N, Q; // ring Z/p^E=Z/N; level Q=p^(E-1)
struct Mat { array<array<int,D>,D> a{}; };
struct Key {
    array<uint16_t,25> b{};
    bool operator==(Key const&o)const{return b==o.b;}
};
struct KeyHash {
    size_t operator()(Key const&k)const{
        uint64_t h=1469598103934665603ULL;
        for(int i=0;i<25;i++){h^=k.b[i];h*=1099511628211ULL;}
        return h;
    }
};
static inline Key keyOf(Mat const& H){
    Key k; for(int i=0;i<D;i++)for(int j=0;j<D;j++) k.b[i*D+j]=(uint16_t)H.a[i][j]; return k;
}
static inline i64 egcd(i64 a,i64 b,i64&x,i64&y){
    i64 old_r=a,r=b,old_s=1,s=0,old_t=0,t=1;
    while(r){i64 q=old_r/r; i64 nr=old_r-q*r; old_r=r;r=nr; i64 ns=old_s-q*s; old_s=s;s=ns; i64 nt=old_t-q*t; old_t=t;t=nt;}
    if(old_r<0){old_r=-old_r;old_s=-old_s;old_t=-old_t;}
    x=old_s;y=old_t;return old_r;
}
// row HNF over Z: canonical upper triangular with positive pivots and entries above pivots reduced mod pivot
static inline i64 fdiv(i64 a,i64 b){ i64 q=a/b,r=a%b; if(r!=0 && ((r>0)!=(b>0))) q--; return q; }
static inline i64 fmod(i64 a,i64 b){ i64 r=a%b; if(r!=0 && ((r>0)!=(b>0))) r+=b; return r; }
static const int MAXR=3*D+4;

// --- modular HNF over Z/N: tabla compacta por exponente de pivote ------
struct GCT { uint16_t g_exp, s, t, q1, q2; };
static vector<GCT> TC;      // [ae][b], ae=0..E (a=P^ae), b=0..N-1
static int T_stride=0;
static int POWP[8];
static uint64_t T_magic=0;
static void init_mod_tables(){
    T_stride=N;
    POWP[0]=1; for(int e=1;e<=E;e++) POWP[e]=POWP[e-1]*P;
    TC.assign((size_t)(E+1)*N, GCT{0,0,0,0,0});
    auto modN=[&](int x){ int r=x%N; if(r<0) r+=N; return r; };
    for(int ae=0;ae<=E;ae++){
        int a=POWP[ae];
        for(int b=0;b<N;b++){
            i64 ss,tt; i64 gg=egcd(a,b,ss,tt);
            int g=(int)gg, s=(int)ss, t=(int)tt;
            int ge=0; while(ge<E && POWP[ge]!=g) ge++;
            GCT c;
            c.g_exp=(uint16_t)ge;
            c.s=(uint16_t)modN(s);
            c.t=(uint16_t)modN(t);
            c.q1=(uint16_t)modN(-b/g);
            c.q2=(uint16_t)modN(a/g);
            TC[(size_t)ae*T_stride+b]=c;
        }
    }
    T_magic=(1ULL<<32)/(uint64_t)N;
}
static inline int mmul(int a,int b){
    uint64_t prod=(uint64_t)(unsigned)a*(unsigned)b;
    uint64_t q=(prod*T_magic)>>32;
    int r=(int)(prod - q*(uint64_t)N);
    if(r>=N) r-=N;
    return r;
}
static inline int msub(int a,int b){ return (a>=b)?(a-b):(a+N-b); }
static Mat row_hnf_mod(const i64 M_in[MAXR][D], int m){
    int A[MAXR][D];
    int nact=0;
    for(int i=0;i<m;i++){
        bool nz=false;
        for(int j=0;j<D;j++){
            i64 v=M_in[i][j]%N; if(v<0) v+=N;
            A[nact][j]=(int)v; if(v) nz=true;
        }
        if(nz) nact++;
    }
    int Hout[D][D];
    for(int j=0;j<D;j++){
        int Prow[D];
        for(int k=0;k<D;k++) Prow[k]=0;
        int ae=E;
        int a=N;
        bool has_pivot=false;
        for(int t=0;t<nact;t++){
            int b=A[t][j];
            if(b==0) continue;
            has_pivot=true;
            if(ae==0){
                for(int k=j;k<D;k++) A[t][k]=msub(A[t][k], mmul(b,Prow[k]));
                continue;
            }
            GCT c=TC[(size_t)ae*T_stride+b];
            int sm=c.s, tm=c.t, q1=c.q1, q2=c.q2;
            int nP[D], nR[D];
            for(int k=j;k<D;k++){
                int v1=mmul(sm,Prow[k]), v2=mmul(tm,A[t][k]);
                int sum=v1+v2; if(sum>=N) sum-=N;
                nP[k]=sum;
                int r1=mmul(q1,Prow[k]), r2=mmul(q2,A[t][k]);
                int rsum=r1+r2; if(rsum>=N) rsum-=N;
                nR[k]=rsum;
            }
            for(int k=j;k<D;k++){ Prow[k]=nP[k]; A[t][k]=nR[k]; }
            ae=c.g_exp; a=POWP[ae];
        }
        if(!has_pivot){
            for(int c=0;c<D;c++) Hout[j][c]=0;
            Hout[j][j]=N;
            continue;
        }
        Prow[j]=a;
        for(int c=0;c<j;c++) Hout[j][c]=0;
        Hout[j][j]=a;
        for(int k=j+1;k<D;k++) Hout[j][k]=Prow[k];
        if(a<N){
            for(int r=0;r<j;r++){
                int x=Hout[r][j];
                if(x==0) continue;
                if(x>=a){
                    int split=x/a;
                    for(int c=j;c<D;c++)
                        Hout[r][c]=msub(Hout[r][c], mmul(split,Prow[c]));
                }
            }
            if(ae>0){
                int qid=(N/a)%N;
                bool nz=false;
                for(int c=j+1;c<D;c++){
                    int v=msub(0, mmul(qid,Prow[c]));
                    A[nact][c]=v; if(v) nz=true;
                }
                A[nact][j]=0;
                if(nz) nact++;
            }
        }
        // compactar filas activas nulas a la derecha de j
        int w=0;
        for(int t=0;t<nact;t++){
            bool nz=false;
            for(int c=j+1;c<D;c++) if(A[t][c]!=0){ nz=true; break; }
            if(nz){
                if(w!=t) for(int c=j+1;c<D;c++) A[w][c]=A[t][c];
                w++;
            }
        }
        nact=w;
    }
    Mat H;
    for(int r=0;r<D;r++) for(int c=0;c<D;c++) H.a[r][c]=Hout[r][c];
    return H;
}
static Mat row_hnf_fixed(i64 M[MAXR][D], int m){
    int r=0;
    for(int j=0;j<D;j++){
        if(r>=m) break;
        int i=r; while(i<m && M[i][j]==0) i++;
        if(i==m) continue;
        if(i!=r) for(int k=0;k<D;k++) swap(M[r][k],M[i][k]);
        i64 a=M[r][j];
        for(int ii=r+1;ii<m;ii++){
            i64 b=M[ii][j];
            if(b==0) continue;
            if(a==0){ for(int k=0;k<D;k++) swap(M[r][k],M[ii][k]); a=M[r][j]; continue; }
            if(fmod(b,a)==0){ i64 q=fdiv(b,a); if(q){ for(int k=0;k<D;k++) M[ii][k]-=q*M[r][k]; } continue; }
            if(fmod(a,b)==0){ i64 q=fdiv(a,b); i64 oldr[D]; for(int k=0;k<D;k++) oldr[k]=M[r][k];
                for(int k=0;k<D;k++){ M[r][k]=M[ii][k]; M[ii][k]=oldr[k]-q*M[ii][k]; }
                a=M[r][j]; continue; }
            i64 s,t; i64 g=egcd(a,b,s,t);
            i64 oldr[D]; for(int k=0;k<D;k++) oldr[k]=M[r][k];
            for(int k=0;k<D;k++){
                i64 nr=s*oldr[k]+t*M[ii][k];
                i64 ni=(-b/g)*oldr[k]+(a/g)*M[ii][k];
                M[r][k]=nr; M[ii][k]=ni;
            }
            a=M[r][j];
        }
        if(M[r][j]<0){ for(int k=0;k<D;k++) M[r][k]=-M[r][k]; }
        i64 piv=M[r][j];
        if(piv){
            for(int ii=0;ii<r;ii++){
                i64 x=M[ii][j];
                if(x){ i64 q=fdiv(x,piv); for(int k=0;k<D;k++) M[ii][k]-=q*M[r][k]; }
            }
        }
        r++;
    }
    Mat H; int rr=0;
    for(int i=0;i<m && rr<D;i++){
        bool nz=false; for(int j=0;j<D;j++) if(M[i][j]!=0){ nz=true; break; }
        if(!nz) continue;
        for(int j=0;j<D;j++) H.a[rr][j]=(int)M[i][j];
        rr++;
    }
    if(rr!=D){ cerr<<"row_hnf rank "<<rr<<"\n"; exit(1); }
    return H;
}
static inline Mat canonical_fixed(i64 rows[MAXR][D], int nrows){
    return row_hnf_mod(rows, nrows);
}
static inline bool isZeroRow(array<int,D> const&r){for(int j=0;j<D;j++) if(r[j]) return false;return true;}
struct Module { Mat H; array<i64,D> diag; i64 size; int size_exp; };
static inline i64 modN(i64 x){ x%=N; if(x<0)x+=N; return x; }
static Mat dualScaled(Mat const&H){
    i64 X[D][D]{};
    for(int c=0;c<D;c++){
        for(int i=0;i<D;i++){
            i64 rhs = (i==c)?N:0;
            for(int j=0;j<i;j++) rhs -= (i64)H.a[j][i] * X[j][c];
            i64 d=H.a[i][i];
            if(rhs % d !=0){ cerr<<"dual noninteger\n"; exit(1); }
            X[i][c]=rhs/d;
        }
    }
    Mat S; for(int i=0;i<D;i++)for(int j=0;j<D;j++) S.a[i][j]=(int)X[i][j];
    return S;
}
static Mat capMat(Module const&A, Module const&B, Mat const* dualA=nullptr, Mat const* dualB=nullptr){
    Mat tmpA, tmpB;
    Mat const* pA=dualA?dualA:&(tmpA=dualScaled(A.H));
    Mat const* pB=dualB?dualB:&(tmpB=dualScaled(B.H));
    i64 rows[MAXR][D]{};
    for(int i=0;i<D;i++) for(int j=0;j<D;j++){
        rows[i][j]=pA->a[i][j];
        rows[D+i][j]=pB->a[i][j];
    }
    Mat K=row_hnf_mod(rows,2*D);
    i64 Xrows[MAXR][D]{};
    for(int c=0;c<D;c++){
        for(int i=0;i<D;i++){
            i64 rhs=(i==c)?N:0;
            for(int j=0;j<i;j++) rhs -= (i64)K.a[j][i]*Xrows[j][c];
            i64 d=K.a[i][i];
            if(rhs%d!=0){ cerr<<"cap noninteger\n"; exit(1); }
            Xrows[i][c]=rhs/d;
        }
    }
    return row_hnf_mod(Xrows, D);
}
static int valP(i64 x){
    int v=0; while(v<E && x%P==0){x/=P;v++;} return v;
}
static Module makeModule(Mat const&H){
    Module m; m.H=H; i64 det=1; int vsum=0;
    for(int i=0;i<D;i++){m.diag[i]=H.a[i][i]; det*=H.a[i][i]; vsum+=valP(H.a[i][i]);}
    i64 tot=1; for(int i=0;i<D;i++) tot*=N;
    if(tot%det){ cerr<<"size nonint\n";exit(1);} m.size=tot/det; m.size_exp=E*D-vsum; return m;
}
static Mat sumMat(Module const&A, Module const&B){
    i64 rows[MAXR][D]{};
    for(int i=0;i<D;i++) for(int j=0;j<D;j++){ rows[i][j]=A.H.a[i][j]; rows[D+i][j]=B.H.a[i][j]; }
    return row_hnf_mod(rows, 2*D);
}
static Mat pmulMat(Module const&A){
    i64 rows[MAXR][D]{};
    for(int i=0;i<D;i++) for(int j=0;j<D;j++) rows[i][j]=(i64)A.H.a[i][j]*P;
    return row_hnf_mod(rows, D);
}
static inline bool containsRowRaw(Mat const&A, int const* y){
    i64 c[D]{};
    for(int k=0;k<D;k++){
        i64 s=y[k];
        for(int i=0;i<k;i++) s -= c[i]*(i64)A.a[i][k];
        if(s==0){ c[k]=0; continue; }
        int d=A.a[k][k];
        if(d==1){ c[k]=s; continue; }
        if(s % d !=0) return false;
        c[k]=s/d;
    }
    return true;
}
static inline bool containsRow(Mat const&A, array<int,D> const&y){
    return containsRowRaw(A, y.data());
}
static bool containsModule(Module const&B, Module const&A){
    for(int r=0;r<D;r++){
        int y[D]; bool z=true;
        for(int j=0;j<D;j++){ y[j]=A.H.a[r][j]; if(y[j]) z=false; }
        if(!z && !containsRowRaw(B.H,y)) return false;
    }
    return true;
}
static int colonVal(Module const&A, Module const&B){
    if(B.size==1) return 0;
    int kmax=0;
    for(int r=0;r<D;r++){
        int const* b=B.H.a[r].data(); bool z=true;
        for(int j=0;j<D;j++){ if(b[j]){ z=false; break; } }
        if(z) continue;
        int vfound=E;
        if(containsRowRaw(A.H, b)) vfound=0;
        else {
            i64 pv=P;
            for(int v=1;v<=E;v++){
                int y[D];
                for(int j=0;j<D;j++) y[j]=(int)((pv*(i64)b[j])%N);
                if(containsRowRaw(A.H, y)){ vfound=v; break; }
                pv=(pv*P)%N;
            }
        }
        kmax=max(kmax,vfound);
        if(kmax==E) break;
    }
    return kmax;
}

// --- SHA-256 ---
static inline uint32_t rotr(uint32_t x,int n){return (x>>n)|(x<<(32-n));}
static string sha256hex(const string &msg){
    static const uint32_t K[64]={
        0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
        0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
        0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
        0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
        0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
        0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
        0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
        0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2};
    uint32_t H[8]={0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19};
    string data=msg; uint64_t bitlen=(uint64_t)msg.size()*8;
    data.push_back((char)0x80);
    while(data.size()%64!=56) data.push_back((char)0);
    for(int i=7;i>=0;i--) data.push_back((char)((bitlen>>(8*i))&0xff));
    for(size_t off=0; off<data.size(); off+=64){
        uint32_t w[64];
        for(int i=0;i<16;i++) w[i]=((uint32_t)(unsigned char)data[off+4*i]<<24)|((uint32_t)(unsigned char)data[off+4*i+1]<<16)|((uint32_t)(unsigned char)data[off+4*i+2]<<8)|((uint32_t)(unsigned char)data[off+4*i+3]);
        for(int i=16;i<64;i++){ uint32_t s0=rotr(w[i-15],7)^rotr(w[i-15],18)^(w[i-15]>>3); uint32_t s1=rotr(w[i-2],17)^rotr(w[i-2],19)^(w[i-2]>>10); w[i]=w[i-16]+s0+w[i-7]+s1; }
        uint32_t a=H[0],b=H[1],c=H[2],d0=H[3],e=H[4],f=H[5],g=H[6],h=H[7];
        for(int i=0;i<64;i++){
            uint32_t S1=rotr(e,6)^rotr(e,11)^rotr(e,25); uint32_t ch=(e&f)^((~e)&g);
            uint32_t t1=h+S1+ch+K[i]+w[i]; uint32_t S0=rotr(a,2)^rotr(a,13)^rotr(a,22); uint32_t maj=(a&b)^(a&c)^(b&c);
            uint32_t t2=S0+maj; h=g;g=f;f=e;e=d0+t1;d0=c;c=b;b=a;a=t1+t2;
        }
        H[0]+=a;H[1]+=b;H[2]+=c;H[3]+=d0;H[4]+=e;H[5]+=f;H[6]+=g;H[7]+=h;
    }
    static const char*hex="0123456789abcdef"; string out; out.reserve(64);
    for(int i=0;i<8;i++) for(int j=3;j>=0;j--){ unsigned x=(H[i]>>(8*j))&0xff; out.push_back(hex[x>>4]); out.push_back(hex[x&15]); }
    return out;
}
struct Descriptor {
    int si, spi, pi_ct;
    vector<pair<int,int>> pre;
    long long sum_abs, cap_abs, colon_ii_len, colon_sum_len;
    array<long long,16> sr{}, cr{};
    array<long long,4> colhist{};
};
static string serDesc(Descriptor const&d){
    ostringstream o;
    o<<d.si<<','<<d.spi<<','<<d.pi_ct<<'|'<<d.pre.size();
    for(auto&pr:d.pre) o<<':'<<pr.first<<','<<pr.second;
    o<<'|'<<d.sum_abs<<','<<d.cap_abs<<','<<d.colon_ii_len<<','<<d.colon_sum_len<<'|';
    for(int i=0;i<16;i++) o<<d.sr[i]<<',';
    o<<'|'; for(int i=0;i<16;i++) o<<d.cr[i]<<',';
    o<<'|'; for(int i=0;i<4;i++) o<<d.colhist[i]<<',';
    return o.str();
}

struct Ops {
    unordered_map<Key,int,KeyHash> idx;
    vector<Module> mods;
    vector<Mat> duals;
    vector<Descriptor> desc;
    vector<int> pi_idx;
    int add(Mat const&H){
        Key k=keyOf(H); auto it=idx.find(k); if(it!=idx.end()) return it->second;
        int id=mods.size(); idx.emplace(k,id); mods.push_back(makeModule(H));
        duals.push_back(dualScaled(H));
        desc.push_back(Descriptor{}); pi_idx.push_back(-1);
        return id;
    }
};
static double nowsec(){ using namespace chrono; return duration<double>(steady_clock::now().time_since_epoch()).count(); }

static string solveOne(int p,int e,int Hv[3][3]){
    Ops ops;
    { i64 rows[MAXR][D]{}; rows[0][D-1]=1; ops.add(canonical_fixed(rows,1)); }
    for(int c=0;c<3;c++){
        array<i64,D> g1{}, g2{};
        for(int i=0;i<3;i++) g1[i]=(i64)((P*Hv[i][c])%N);
        g1[D-1]=1; g2[D-2]=P;
        i64 rows[MAXR][D]{};
        for(int j=0;j<D;j++){ rows[0][j]=g1[j]; rows[1][j]=g2[j]; }
        ops.add(canonical_fixed(rows,2));
    }
    auto &mods=ops.mods; auto &desc=ops.desc;
    int i=0; long long pairs=0;
    while(i<(int)mods.size()){
        Module Am=mods[i];
        Mat piH=pmulMat(Am);
        int pid=ops.add(piH); ops.pi_idx[i]=pid;
        for(int j=0;j<=i;j++){
            Module Aj=mods[j];
            int sid,cid;
            bool am_sub_aj=false, aj_sub_am=false;
            if(i==j){ sid=i; cid=i; am_sub_aj=aj_sub_am=true; }
            else if(Am.size < Aj.size){
                if(containsModule(Aj,Am)){ sid=j; cid=i; am_sub_aj=true; }
                else { sid=ops.add(sumMat(Am,Aj)); cid=ops.add(capMat(Am,Aj,&ops.duals[i],&ops.duals[j])); }
            } else if(Aj.size < Am.size){
                if(containsModule(Am,Aj)){ sid=i; cid=j; aj_sub_am=true; }
                else { sid=ops.add(sumMat(Am,Aj)); cid=ops.add(capMat(Am,Aj,&ops.duals[i],&ops.duals[j])); }
            } else {
                sid=ops.add(sumMat(Am,Aj)); cid=ops.add(capMat(Am,Aj,&ops.duals[i],&ops.duals[j]));
            }
            if(i!=j){
                if(sid==j || cid==i) am_sub_aj=true;
                if(sid==i || cid==j) aj_sub_am=true;
            }
            int sexp=ops.mods[sid].size_exp, cexp=ops.mods[cid].size_exp;
            auto upd=[&](int r,int other,bool other_subset){
                desc[r].sr[sexp]++; desc[r].cr[cexp]++;
                if(sid==r) desc[r].sum_abs++;
                if(cid==r) desc[r].cap_abs++;
                int k1 = other_subset ? 0 : colonVal(ops.mods[r],ops.mods[other]);
                long long len1=1; for(int z=0;z<E-k1;z++) len1*=P;
                desc[r].colon_sum_len+=len1; desc[r].colhist[k1]++;
            };
            if(i==j) upd(i,i,true);
            else { upd(i,j,aj_sub_am); upd(j,i,am_sub_aj); }
            pairs++;
        }
        i++;
    }
    int n=mods.size();
    // fill pi-dependent fields
    for(int k=0;k<n;k++){
        int pc=ops.pi_idx[k]; desc[k].si=mods[k].size_exp; desc[k].spi=mods[pc].size_exp;
        desc[k].colon_ii_len=N;
    }
    vector<map<int,int>> pre(n);
    vector<int> pi_ct(n,0);
    for(int j=0;j<n;j++){ int t=ops.pi_idx[j]; pi_ct[t]++; pre[t][mods[j].size_exp]++; }
    vector<string> items; items.reserve(n);
    for(int k=0;k<n;k++){
        desc[k].pi_ct=pi_ct[k];
        desc[k].pre.clear(); for(auto &kv:pre[k]) desc[k].pre.push_back({kv.first,kv.second});
        items.push_back(serDesc(desc[k]));
    }
    sort(items.begin(),items.end());
    // sizes_sorted encoded as histogram by exponent
    array<int,16> sizes_ct{}; for(auto&m:mods) sizes_ct[m.size_exp]++;
    string canon;
    canon += "N="+to_string(n)+";S=";
    for(int z=0;z<16;z++){ canon+=to_string(sizes_ct[z]); canon+=','; }
    canon+=";D="+to_string(n)+";";
    for(auto&it:items){ canon+=it; canon+='\n'; }
    return to_string(n)+" "+sha256hex(canon);
}
int main(int argc,char**argv){
    if(argc<4){ cerr<<"usage: input output threads\\n"; return 1; }
    // args: p e input output [threads]? Use argv[1]=p argv[2]=e argv[3]=input argv[4]=output
    int p=atoi(argv[1]), e=atoi(argv[2]);
    P=p; E=e; N=1; for(int i=0;i<E;i++) N*=P; Q=N/P; init_mod_tables();
    if(argc<5){ cerr<<"usage: p e input output [threads]\\n"; return 1; }
    string inf=argv[3], outf=argv[4]; int threads=argc>5?atoi(argv[5]):8;
    vector<pair<string,array<int,9>>> tasks;
    { ifstream f(inf); string line; while(getline(f,line)){ if(line.empty()) continue; istringstream ss(line); string id; ss>>id; array<int,9> a; for(int k=0;k<9;k++) ss>>a[k]; tasks.push_back({id,a}); } }
    ofstream of(outf);
    atomic<int> nxt{0}; atomic<int> done{0}; mutex mu;
    vector<thread> ths;
    for(int t=0;t<threads;t++) ths.emplace_back([&](){
        while(true){ int idx=nxt.fetch_add(1); if(idx>=(int)tasks.size()) break;
            int Hv[3][3]; for(int k=0;k<9;k++) Hv[k/3][k%3]=tasks[idx].second[k];
            string res=tasks[idx].first+" "+solveOne(p,e,Hv);
            { lock_guard<mutex> lk(mu); of<<res<<"\n"; of.flush(); int d=++done;
              if(d%50==0 || d==(int)tasks.size()) cerr<<"DONE "<<d<<"/"<<tasks.size()<<"\n"; }
        }
    });
    for(auto&t:ths) t.join();
    return 0;
}
