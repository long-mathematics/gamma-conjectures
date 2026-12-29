// Compute [t^L] det((2 + t*y)I - A(t)) after checking the two limiting roots over Z.
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <flint/flint.h>
#include <flint/fmpz.h>
#include <flint/fmpz_vec.h>
#include <flint/nmod.h>
#include <flint/nmod_mat.h>
#include <flint/nmod_poly.h>
#include <flint/ulong_extras.h>
#include "hess.hh"

static void check(bool ok) {
    if (!ok) std::abort();
}

struct Mat {
    nmod_mat_t t;
    Mat(int n,int k,ulong p) { nmod_mat_init(t,n,k,p); }
    Mat(const Mat& B) { nmod_mat_init_set(t,B.t); }
    Mat(Mat&& B) noexcept { nmod_mat_init(t,0,0,B.t->mod.n);nmod_mat_swap(t,B.t); }
    ~Mat() { nmod_mat_clear(t); }
    ulong& operator()(int i,int j) {return nmod_mat_entry(t,i,j);}
    bool zero() const { return nmod_mat_is_zero(t); }
};
using List=std::vector<Mat>;

// Each pivot column is the pivot coordinate vector plus one column of U.
// Change to this basis, then multiply the pivot basis vectors by t^(-1).
static int step(List& A,Mat& N,int n,ulong p) {
    Mat W(N.t->c,n,p);
    nmod_mat_transpose(W.t,N.t);
    int k=nmod_mat_rref(W.t), m=n-k;
    check(k>0 && m>0);
    std::vector<int> ix;
    std::vector<bool> used(n,false);
    for(int i=0;i<k;i++){
        int j=0;
        while(j<n && W(i,j)==0)j++;
        check(j<n && W(i,j)==1 && !used[j]);
        used[j]=true;
        ix.push_back(j);
    }
    for(int j=0;j<n;j++)if(!used[j])ix.push_back(j);
    Mat U(m,k,p);
    for(int i=0;i<k;i++)for(int j=0;j<m;j++) U(j,i)=W(i,ix[j+k]);
    Mat top(k,n,p),left(m,n,p),other(n,m,p),right(n,k,p);
    List Z;
    Z.reserve(A.size()+1);
    for(size_t j=0;j<=A.size();j++)Z.emplace_back(n,n,p);
    for(size_t h=0;h<A.size();h++) {
        Mat& B=A[h];
        if(B.zero())continue;
        for(int i=0;i<k;i++)for(int j=0;j<n;j++)top(i,j)=B(ix[i],ix[j]);
        nmod_mat_mul(left.t,U.t,top.t);
        for(int i=0;i<m;i++)for(int j=0;j<n;j++)
            left(i,j)=nmod_sub(B(ix[i+k],ix[j]),left(i,j),B.t->mod);
        for(int i=0;i<n;i++)for(int j=0;j<m;j++)
            other(i,j)=i<k?top(i,j+k):left(i-k,j+k);
        nmod_mat_mul(right.t,other.t,U.t);
        for(int i=0;i<n;i++) {
            for(int j=0;j<k;j++){
                ulong v=nmod_add(right(i,j),i<k?top(i,j):left(i-k,j),B.t->mod);
                if(i<k)Z[h](i,j)=v;
                else if(h)Z[h-1](i,j)=v;
                else check(!v);
            }
            for(int j=0;j<m;j++)Z[h+(i<k)](i,j+k)=other(i,j);
        }
    }
    while(Z.size()>2 && Z.back().zero())Z.pop_back();
    A.swap(Z);
    return k;
}

static int leading(List& A,int n,int L,ulong p,std::vector<ulong>& out) {
    Mat P(n,n,p),N(n,n,p),tmp(n,n,p);
    nmod_t mod=N.t->mod;
    const int s=8;
    int active=n;
    for(int depth=0;depth<=n;depth++){
        if(active<n/3){
            // On the complementary quotient f(A0) vanished at the previous step.
            // In the new constant matrix f(A0) therefore has only active initial columns.
            Mat V(n,active,p), R(n,active,p);
            for(int i=0;i<n;i++)for(int j=0;j<active;j++)V(i,j)=A[0](i,j);
            for(int i=0;i<active;i++)V(i,i)=nmod_sub(V(i,i),2,mod);
            for(int h=0;h<s;h++){
                nmod_mat_mul(R.t,A[0].t,V.t);
                nmod_mat_scalar_mul(V.t,V.t,2);
                nmod_mat_add(V.t,V.t,R.t);
            }
            if(!V.zero()){
                active=step(A,V,n,p);
                continue;
            }
        }
        // Check the full identity afresh before extracting any coefficients.
        nmod_mat_set(P.t,A[0].t);
        for(int i=0;i<n;i++)P(i,i)=nmod_add(P(i,i),2,mod);
        for(int j=1;j<s;j*=2){
            nmod_mat_mul(tmp.t,P.t,P.t);
            nmod_mat_swap(P.t,tmp.t);
        }
        nmod_mat_mul(tmp.t,P.t,A[0].t);
        nmod_mat_scalar_mul(N.t,P.t,2);
        nmod_mat_sub(N.t,tmp.t,N.t);
        if(N.zero()) {
            check(A.size()>=2);
            nmod_mat_scalar_mul(P.t,P.t,n_invmod(nmod_pow_ui(4,s,mod),p));
            nmod_mat_mul(tmp.t,P.t,P.t);
            check(nmod_mat_equal(tmp.t,P.t));
            check(nmod_mat_trace(P.t)==ulong(L));
            nmod_mat_mul(tmp.t,P.t,A[1].t);
            nmod_poly_t f;
            nmod_poly_init(f,p);
            if(n<=256)charpoly_hessenberg(f,tmp.t);
            else nmod_mat_charpoly(f,tmp.t);
            check(nmod_poly_degree(f)==n);
            for(int i=0;i<n-L;i++)check(nmod_poly_get_coeff_ui(f,i)==0);
            ulong scale=nmod_pow_ui(4,n-L,mod);
            for(int i=0;i<=L;i++)out[i]=nmod_mul(nmod_poly_get_coeff_ui(f,i+n-L),scale,mod);
            nmod_poly_clear(f);
            return depth;
        }
        active=step(A,N,n,p);
    }
    return -1;
}

int main(){
    static_assert(FLINT_BITS==64);
    std::ios::sync_with_stdio(false);
    int n,d,L,bits;
    if(!(std::cin>>n>>d>>L>>bits)||n<1||n>384||d<2||d>64||L<1||L>n||bits<1||bits>65536)return 1;
    std::vector<slong> a(n*n*d);
    for(auto& v:a)if(!(std::cin>>v))return 1;
    ulong p=1UL<<26;
    fmpz_t mod;
    fmpz_init_set_ui(mod,1);
    fmpz *z=_fmpz_vec_init(L+1);
    std::vector<ulong> out(L+1);
    int maxdepth=0;
    while(fmpz_bits(mod)<=ulong(bits)+1){
        p=n_nextprime(p,1);
        check(p<(1UL<<27)&&n_is_prime(p));
        List A;
        A.reserve(d);
        for(int h=0;h<d;h++){
            A.emplace_back(n,n,p);
            for(int i=0;i<n;i++)for(int j=0;j<n;j++)
                A[h](i,j)=nmod_set_si(a[h*n*n+i*n+j],A[h].t->mod);
        }
        int depth=leading(A,n,L,p,out);
        if(depth<0)return 2;
        maxdepth=std::max(maxdepth,depth);
        for(int i=0;i<=L;i++)fmpz_CRT_ui(z+i,z+i,mod,out[i],p,1);
        fmpz_mul_ui(mod,mod,p);
    }
    std::cout<<maxdepth<<"\n"<<std::flush;
    for(int i=0;i<=L;i++){fmpz_print(z+i);std::putchar(i<L?' ':'\n');}
    fmpz_clear(mod);
    _fmpz_vec_clear(z,L+1);
}
