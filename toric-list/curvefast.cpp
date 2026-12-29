// Characteristic polynomial of a one-parameter integer polynomial matrix.
// Input n, number of layers, interpolation degree bound, bit bound, layers.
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

int main() {
    static_assert(FLINT_BITS==64);
    std::ios::sync_with_stdio(false);
    int n,k,m,bits;
    if(!(std::cin>>n>>k>>m>>bits) || n<1 || n>256 || k<1 || k>48 ||
       m<1 || m>16*n || bits<1 || bits>65536) return 1;
    std::vector<slong> values(k*n*n);
    for(auto& v:values) if(!(std::cin>>v)) return 1;
    std::vector<ulong> xx(m+1),yy((m+1)*(n+1)),coeff(k*n*n);
    for(int j=0;j<=m;j++) xx[j]=j;
    fmpz_t mod;
    fmpz_init_set_ui(mod,1);
    fmpz *all=_fmpz_vec_init((m+1)*(n+1));
    ulong p=1UL<<26;
    while(fmpz_bits(mod)<=ulong(bits)+1) {
        p=n_nextprime(p,1);
        if(p>=(1UL<<27) || !n_is_prime(p)) return 2;
        nmod_mat_t A;
        nmod_mat_init(A,n,n,p);
        nmod_poly_t f;
        nmod_poly_init(f,p);
        for(size_t i=0;i<values.size();i++) coeff[i]=nmod_set_si(values[i],A->mod);
        for(int s=0;s<=m;s++){
            for(int i=0;i<n;i++) for(int j=0;j<n;j++){
                int h=i*n+j;
                ulong cur=coeff[h+(k-1)*n*n];
                for(int l=k-2;l>=0;l--)
                    cur=nmod_add(nmod_mul(cur,s,A->mod),coeff[h+l*n*n],A->mod);
                nmod_mat_entry(A,i,j)=cur;
            }
            charpoly_hessenberg(f,A);
            if(nmod_poly_degree(f)!=n) return 3;
            for(int i=0;i<=n;i++) yy[i*(m+1)+s]=nmod_poly_get_coeff_ui(f,i);
        }
        for(int i=0;i<=n;i++){
            nmod_poly_interpolate_nmod_vec(f,xx.data(),yy.data()+i*(m+1),m+1);
            for(int j=0;j<=m;j++){
                auto a=all+i*(m+1)+j;
                fmpz_CRT_ui(a,a,mod,nmod_poly_get_coeff_ui(f,j),p,1);
            }
        }
        fmpz_mul_ui(mod,mod,p);
        nmod_mat_clear(A);
        nmod_poly_clear(f);
    }
    for(int i=0;i<=n;i++) {
        for(int j=0;j<=m;j++) {
            fmpz *v=all+i*(m+1)+j;
            if(fmpz_bits(v)>ulong(bits)) return 4;
            fmpz_print(v);
            putchar(j==m?'\n':' ');
        }
    }
    _fmpz_vec_clear(all,(m+1)*(n+1));
    fmpz_clear(mod);
    return 0;
}
