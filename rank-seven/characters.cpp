// Raw dual Joseph characters restricted to the regular cocharacters.
// Compile with assertions and C++17. The binary output is for temporary use.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <unordered_map>
#include <vector>
using namespace std;
using Index = array<int,8>;
using Weight = uint64_t;
using Multiplicity = int64_t;
using Character = unordered_map<Weight,Multiplicity>;
constexpr int width=257;

int get(Weight x,int i) { return int((x>>(8*i))&255)-64; }
Weight put(Weight x,int i,int y) {
    assert(-7<=y && y<=7);
    uint64_t mask=uint64_t(255)<<(8*i);
    return (x&~mask) | (uint64_t(y+64)<<(8*i));
}
void add(Multiplicity& a, Multiplicity b) {
    bool overflow=__builtin_add_overflow(a,b,&a);
    assert(!overflow);
}
Weight subroot(Weight x,int n,int i,int h) {
    if (i+1==n) return put(x,i,get(x,i)-2*h);
    int a=get(x,i), b=get(x,i+1);
    return put(put(x,i,a-h),i+1,b+h);
}
int pairing(Weight x,int n,int i) {
    return get(x,i)-(i+1==n?0:get(x,i+1));
}
Character string_op(const Character& f,int n,int i) {
    assert(0<=i && i<n);
    Character g;
    g.reserve(f.size()*2);
    for (auto [x,c]:f) {
        assert(c>0);
        int d=pairing(x,n,i);
        if (d>=0) for(int h=0;h<=d;++h) add(g[subroot(x,n,i,h)],c);
        else for(int h=d+1;h<=-1;++h) add(g[subroot(x,n,i,h)],-c);
    }
    for (auto it=g.begin();it!=g.end();) {
        assert(it->second>=0);
        if (!it->second) it=g.erase(it); else ++it;
    }
    return g;
}

int main(int argc,char**argv) {
    assert(argc==2 && sizeof(Multiplicity)==8);
    int n,k,N;
    cin>>n>>k>>N;
    assert(cin && n<=8 && 1<=k && k<=n && N>0);
    vector<Index> torus(N);
    vector<Weight> top(N);
    vector<vector<int>> words(N);
    for (int j=0;j<N;++j) {
        for (int i=0;i<n;++i) cin>>torus[j][i];
        for (int i=0;i<n;++i) {
            int y;
            cin>>y;
            assert(cin);
            top[j]=put(top[j],i,y);
        }
        int l;
        cin>>l;
        assert(cin && l>=0 && l<=n*n);
        words[j].resize(l);
        for (int& i:words[j]) cin>>i;
        assert(cin);
    }
    // Each row has width entries for exponents -128 through 128.
    vector<Multiplicity> values(size_t(N)*N*width);
    #pragma omp parallel for schedule(dynamic)
    for(int j=0;j<N;++j) {
        Character f={{top[j],1}};
        for(int i:words[j]) f=string_op(f,n,i);
        Multiplicity degree=0;
        for(auto [x,c]:f) {
            add(degree,c);
            for(int i=0;i<n;++i) if(i+1!=k)
                assert(f.at(subroot(x,n,i,pairing(x,n,i)))==c);
            // Negate for the dual. Contract with every signed permutation.
            Index v{};
            for(int i=0;i<n;++i) v[i]=-get(x,i);
            for(int l=0;l<N;++l) {
                int e=inner_product(v.begin(),v.end(),torus[l].begin(),0);
                assert(-128<=e && e<=128);
                add(values[(size_t(j)*N+l)*width+128+e],c);
            }
        }
        for (int l=0;l<N;++l) {
            auto start=values.begin()+(size_t(j)*N+l)*width;
            assert(accumulate(start,start+width,Multiplicity(0))==degree);
        }
    }
    ofstream out(argv[1],ios::binary);
    out.write(reinterpret_cast<const char*>(values.data()),values.size()*sizeof(Multiplicity));
    out.close();
    assert(out);
}
