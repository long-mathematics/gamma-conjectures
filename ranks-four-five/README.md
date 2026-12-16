# Gamma Conjecture II for symplectic flags of ranks four and five

[Manuscript](ranks-four-five.pdf) · [TeX](main.tex) · [Automated audit](ranks-four-five-audit.md) · [Verifier](../anc/flags45.py) · [Certificates](../anc/certificates.json)

Christopher D. Long submitted this manuscript as [Hexagon 2612.02741v1](https://hexagonmath.org/abs/2612.02741) on 15 December 2026 in New York under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The submission reports primarily AI-generated text and no human verification.

The proposed proof treats the 15 nonempty partial flag types in ambient dimension eight and the 31 in dimension ten. Sections 2 and 3 give an ordinary integrality argument and transfer through line and two-plane bundles. Sections 4 and 5 identify the exterior columns by finite Laplace transport, enumerate the possible central completions up to sign and realize a representative by mutations from the Samokhin–van der Kallen collection. For the related all-rank results see [complete symplectic flags](../symplectic-flags/).

## Check the submitted data

Use Python 3.12 with the [pinned packages](../requirements.txt) and assertions enabled. Run these commands at the repository root. The shorter check takes the exterior columns as input, reconstructs the central blocks and replays all 1,928 signed mutations. It also checks the [expected transcript](../anc/flags45.log).

```sh
python verify.py --only anc/flags45.log
```

To recompute all 289 exterior columns from scratch on a Unix system with eight workers and compare the output as JSON, run the following. For serial execution omit the worker option.

```sh
python anc/flags45.py --workers 8 --out regenerated.json
python -c 'import json; assert json.load(open("regenerated.json")) == json.load(open("anc/certificates.json"))'
```

For a single case use, for example, `python anc/flags45.py --case 5 4 --workers 8`. The full run can take considerably longer than the integer check. No external certificates are read in this mode.

| Space | Simple nonzero columns | Central rank | Central lists up to signs | Right moves | Left moves |
|---|---:|---:|---:|---:|---:|
| IG(2,8) | 21 | 3 | 16 | 72 | 0 |
| IG(3,8) | 30 | 2 | 2 | 371 | 1 |
| LG(4,8) | 15 | 1 | 1 | 91 | 0 |
| IG(2,10) | 36 | 4 | 125 | 200 | 5 |
| IG(3,10) | 80 | 0 | 1 | 735 | 32 |
| IG(4,10) | 77 | 3 | 16 | 189 | 115 |
| LG(5,10) | 30 | 2 | 2 | 117 | 0 |

The word lengths are for the deterministic completions in Table 2. The proof allows further mutations inside each central group and does not specify an individual smoothing. The checks establish finite identities and bounds. The analytic comparison and categorical arguments still require mathematical review.

The submission sources are the TeX file and the two files linked above under `anc/`, at commit `d86427903bd753e7f81f24cd87d35cc43e47352c`. To rebuild the paper, run pdfLaTeX three times on `main.tex` in this directory.
