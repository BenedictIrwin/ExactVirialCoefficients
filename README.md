# ExactVirialCoefficients

**Exact virial coefficients of model fluids, found from high-precision numbers.**

The virial series writes the pressure of a gas as a power series in density, βP/ρ = 1 + B₂ρ + B₃ρ² + B₄ρ³ + …, and each coefficient Bₙ(T) is an integral over the positions of n particles. For most potentials only B₂ and B₃ are known in closed form, and the higher coefficients are computed numerically, often by Monte Carlo. This repository collects working papers that obtain them exactly. We compute the integrals that make up a coefficient to high precision, and [Vitrify Exact Learning](https://arxiv.org/abs/2611.30886) works back from those numbers to a differential equation, an integer relation or a closed form. Each result is then checked against independent values it was not shown.

Every paper states what is proved, what is computed exactly and what is checked numerically, and what the earlier literature already had. The *status* column gives the result of our literature search when the paper was written: **new** means a partial search found no earlier statement of the result; **known** means the result, or its main input, is in the literature and the paper adds a new form, a check or a correction.

## Layout

Results are filed by the pair potential, then by the coefficient:

    <potential>/<coefficient>/<result>.pdf
    <potential>/<coefficient>/            data files and a script that evaluates the result

A new potential, coefficient or result adds a folder or a file without moving the existing ones.

| Potential | Coefficients |
|---|---|
| [square-well](#square-well-fluid) | B₄ |

## Square-well fluid

The pair potential is a hard core of diameter σ with an attractive well of depth ε out to λσ. B₂ is elementary, and B₃ was given in closed form for 1 ≤ λ ≤ 2 by Kihara (Rev. Mod. Phys. 27, 412 (1955)). Every Bₙ is a polynomial in x = e^(ε/kT) − 1, so a closed form for Bₙ means a closed form for each coefficient of that polynomial as a function of λ.

| Coefficient | Paper | Status | Date |
|---|---|---|---|
| B₄ | [The exact fourth virial coefficient of the square-well fluid for 1 < λ < 2](square-well/B4/b4-square-well-1-to-2.pdf) | new | 17 Dec 2026 |

B₄ is a polynomial of degree six in x. Its coefficients are built from polynomials in λ, square roots of quartics in λ and inverse cosines that are dihedral angles of tetrahedra, and they change form only at λ = √2, φ = (1 + √5)/2, √3 and √(2 + √3). The complete-graph part splits into eleven hard-sphere integrals with contact distances 1 and λ. Four of them are additive mixtures, and two of those reproduce the known results of Blaak and of Labík and Kolafa. The other seven are nonadditive, and three of these needed an integer-relation search over the dihedral angles of the extremal tetrahedron. The values agree with independent 40-digit quadrature to about 10⁻³⁹. Earlier values were numerical, at λ = 1.1, 1.5 and 2 (Katsura; Barker and Monaghan; Hauge; Sevick and Monson) and as fits over 1.2 ≤ λ ≤ 2 (Elliott, Schultz and Kofke, J. Chem. Phys. 143, 114110 (2015)). Those fits differ from the exact coefficients by up to about 1.5%.

The folder also holds the formulas as data:

- [class_integrals.json](square-well/B4/class_integrals.json): the eleven class integrals T on each interval, as sympy expressions in L = λ;
- [b4_coefficients.json](square-well/B4/b4_coefficients.json): the coefficient of each power of x in B₄/b₀³ on each interval, with b₀ = 2πσ³/3;
- [b4.py](square-well/B4/b4.py): evaluates them. It needs sympy and mpmath; `python b4.py 1.5` prints the seven coefficients at λ = 1.5, and `python b4.py 1.5 2` prints B₄/b₀³ at λ = 1.5 and kT/ε = 2.

## Citing

Cite each paper by its title, author, date and the URL of its PDF in this repository, for example: B. W. J. Irwin, The exact fourth virial coefficient of the square-well fluid for 1 < λ < 2, ExactVirialCoefficients (2026), https://github.com/BenedictIrwin/ExactVirialCoefficients/blob/main/square-well/B4/b4-square-well-1-to-2.pdf.

