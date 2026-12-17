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
| [dipolar-hard-spheres](#dipolar-hard-spheres) | B₃ |
| [14 further families](#collected-b-and-b-results) | B₂, B₃ |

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

## Dipolar hard spheres

Hard spheres of diameter σ carrying point dipoles μ, with the coupling λ = μ²/(kTσ³). B₂ is a known series in λ. Every coefficient of the λ-expansion of B₃ has the form π²σ⁶(a + b ln 2) with rational a and b.

| Coefficient | Paper | Status | Date |
|---|---|---|---|
| B₃ | [The third virial coefficient of dipolar hard spheres as an exact series to λ⁶⁰](dipolar-hard-spheres/B3/b3-dipolar-hard-spheres-series.pdf) | new from λ⁵ | 17 Dec 2026 |

The terms through λ⁴ were known exactly (Elfimova, Ivanov and Camp, Phys. Rev. E 86, 021126 (2012), Eq. (10)), and the exact table reproduces them to 60 digits. From λ⁵ to λ¹² only three-figure Monte Carlo values had been published (Joslin and Goldman, Mol. Phys. 79 (1993)); the exact values agree with them within 0.54%. Summed to λ⁶⁰ the series gives B₃ to better than 10⁻¹² for λ ≤ 4. [coefficients.json](dipolar-hard-spheres/B3/coefficients.json) holds the exact rationals A_N, B_N of B₃/b₀² = 5/8 + Σ (A_N + B_N ln 2) λᴺ, b₀ = 2πσ³/3, for N = 2…60.

## Collected B₂ and B₃ results

These working papers collect 956 B₂ and B₃ results from our results database. Each family has one paper that covers both coefficients and is filed under both. The paper opens with the main exact results in typeset form, how they were derived and found, checks recomputed for the paper, and the literature. The written papers for Morse, Kihara, Mie, multipoles and tails, and soft and damped cores have no appendix; `results.json` beside each PDF holds every record for the family, including the same results at other parameters and the full forms. The six group papers (hard and stepped bodies, orientation integrals and couplings, polymers, model molecules and force-field molecules) still end with a catalogue of every result and are under review. Each catalogue entry gives the form found (a closed form, a differential equation, a recurrence or a series) and the program in the Generalised Exact Learning (GEL) language that reproduces it from numbers. In that language `!∂?` asks for a differential equation, `!σ?` asks for a recurrence and `⍟` solves it; *derived* means the result was derived by hand and checked numerically. Each entry also gives the date the result was first had and its literature status with links. Many results are standard and are included to show what Exact Learning recovers, with the earlier work cited. *Not found* means a partial search found no earlier statement; it is weaker than the **new** status of the papers above.

Two literature checks are worth stating here. The Morse B₃ has an exact triple series with the rational triangle kernel 8[(a+b+c)³+abc]/[(a+b)(b+c)(c+a)]³, which we did not find in the literature, where the Morse B₃ is numerical. The Lennard-Jones B₃ series in the Mie paper is Kihara's high-temperature expansion in powers of T*^(−1/2), with each coefficient now an exact double Barnes integral known to 10⁻¹³; Kihara's six tabulated coefficients agree with them to 2×10⁻⁴. The Gaussian-core B₃ is Eq. (B3) of Louis, Bolhuis and Hansen (Phys. Rev. E 62, 7961 (2000)).

| Family | Coefficient | Paper | Main exact results | Results | Known | Not found in a partial search |
|---|---|---|---|---|---|---|
| Mie and Lennard-Jones potentials | B₂ | [b2-b3-mie.pdf](mie/B2/b2-b3-mie.pdf) | quantum corrections in ₚFₚ with algebraic parameters; B₃ as Kihara's series with exact Barnes coefficients | 25 | 12 | 12 |
| Mie and Lennard-Jones potentials | B₃ | [b2-b3-mie.pdf](mie/B3/b2-b3-mie.pdf) | quantum corrections in ₚFₚ with algebraic parameters; B₃ as Kihara's series with exact Barnes coefficients | 27 | 1 | 0 |
| The Kihara potential | B₂ | [b2-b3-kihara.pdf](kihara/B2/b2-b3-kihara.pdf) | ħ² and ħ⁴ corrections in closed form; B₃ as an exact Legendre moment series | 14 | 6 | 8 |
| The Kihara potential | B₃ | [b2-b3-kihara.pdf](kihara/B3/b2-b3-kihara.pdf) | ħ² and ħ⁴ corrections in closed form; B₃ as an exact Legendre moment series | 4 | 0 | 1 |
| The Morse potential | B₂ | [b2-b3-morse.pdf](morse/B2/b2-b3-morse.pdf) | B₃ as a triple series with a rational kernel; an order-7 equation for B₂ | 8 | 4 | 0 |
| The Morse potential | B₃ | [b2-b3-morse.pdf](morse/B3/b2-b3-morse.pdf) | B₃ as a triple series with a rational kernel; an order-7 equation for B₂ | 1 | 0 | 1 |
| The 12-6-4 ion--induced-dipole potential | B₂ | [b2-b3-multipoles-and-tails.pdf](ion-induced-dipole-12-6-4/B2/b2-b3-multipoles-and-tails.pdf) | coupling series with ₁F₁ coefficients (shared paper with the two rows below) | 9 | 0 | 8 |
| The 12-6-4 ion--induced-dipole potential | B₃ | [b2-b3-multipoles-and-tails.pdf](ion-induced-dipole-12-6-4/B3/b2-b3-multipoles-and-tails.pdf) | coupling series with ₁F₁ coefficients (shared paper with the two rows below) | 4 | 0 | 0 |
| Lennard-Jones molecules with point quadrupoles | B₂ | [b2-b3-multipoles-and-tails.pdf](lennard-jones-quadrupoles/B2/b2-b3-multipoles-and-tails.pdf) | all-order quadrupole series with exact orientation moments | 4 | 0 | 4 |
| Lennard-Jones molecules with point quadrupoles | B₃ | [b2-b3-multipoles-and-tails.pdf](lennard-jones-quadrupoles/B3/b2-b3-multipoles-and-tails.pdf) | all-order quadrupole series with exact orientation moments | 1 | 0 | 0 |
| Polar and polarizable molecules | B₂ | [b2-b3-multipoles-and-tails.pdf](polar-and-induction/B2/b2-b3-multipoles-and-tails.pdf) | Stockmayer and induced-dipole B₃ series; multipole angular moments | 18 | 2 | 0 |
| Polar and polarizable molecules | B₃ | [b2-b3-multipoles-and-tails.pdf](polar-and-induction/B3/b2-b3-multipoles-and-tails.pdf) | Stockmayer and induced-dipole B₃ series; multipole angular moments | 5 | 0 | 1 |
| Soft-core potentials | B₃ | [b3-soft-and-damped-cores.pdf](soft-core/B3/b3-soft-and-damped-cores.pdf) | Gaussian core (known), logarithmic core; shared with Tang–Toennies | 5 | 1 | 0 |
| The Tang--Toennies potential | B₂ | [b2-b3-soft-and-damped-cores.pdf](tang-toennies/B2/b2-b3-soft-and-damped-cores.pdf) | entire temperature series; one numerical scheme | 1 | 0 | 0 |
| The Tang--Toennies potential | B₃ | [b2-b3-soft-and-damped-cores.pdf](tang-toennies/B3/b2-b3-soft-and-damped-cores.pdf) | entire temperature series; one numerical scheme | 2 | 0 | 0 |
| Hard, stepped and constrained bodies | B₂ | [b2-b3-hard-and-stepped-bodies.pdf](hard-and-stepped-bodies/B2/b2-b3-hard-and-stepped-bodies.pdf) | triangle and box moments, exclusion laws, surface-layer equations | 21 | 0 | 0 |
| Hard, stepped and constrained bodies | B₃ | [b2-b3-hard-and-stepped-bodies.pdf](hard-and-stepped-bodies/B3/b2-b3-hard-and-stepped-bodies.pdf) | triangle and box moments, exclusion laws, surface-layer equations | 38 | 0 | 20 |
| Orientation integrals | B₂ | [b2-orientation-integrals.pdf](orientation-integrals/B2/b2-orientation-integrals.pdf) | Legendre-polynomial averages in closed form or by their equations | 6 | 0 | 0 |
| Orientational couplings | B₃ | [b2-b3-orientational-couplings.pdf](orientational-couplings/B3/b2-b3-orientational-couplings.pdf) | axis-volume and exchange-shell B₃ in ₚFₚ | 83 | 0 | 42 |
| Polymer and ring models | B₂ | [b2-b3-polymers.pdf](polymers/B2/b2-b3-polymers.pdf) | chord-exchange contrasts, closure graphs, polygon moments | 14 | 0 | 0 |
| Polymer and ring models | B₃ | [b2-b3-polymers.pdf](polymers/B3/b2-b3-polymers.pdf) | chord-exchange contrasts, closure graphs, polygon moments | 165 | 0 | 46 |
| Model molecules | B₂ | [b2-b3-model-molecules.pdf](model-molecules/B2/b2-b3-model-molecules.pdf) | bond-length series, angular moments, three-state square-well models | 233 | 4 | 0 |
| Model molecules | B₃ | [b2-b3-model-molecules.pdf](model-molecules/B3/b2-b3-model-molecules.pdf) | bond-length series, angular moments, three-state square-well models | 220 | 11 | 59 |
| Force-field molecules | B₂ | [b2-b3-force-field-molecules.pdf](force-field-molecules/B2/b2-b3-force-field-molecules.pdf) | exact reductions and charge collapses of named force fields | 41 | 1 | 0 |
| Force-field molecules | B₃ | [b2-b3-force-field-molecules.pdf](force-field-molecules/B3/b2-b3-force-field-molecules.pdf) | exact reductions and charge collapses of named force fields | 7 | 0 | 0 |

## Citing

Cite each paper by its title, author, date and the URL of its PDF in this repository, for example: B. W. J. Irwin, The exact fourth virial coefficient of the square-well fluid for 1 < λ < 2, ExactVirialCoefficients (2026), https://github.com/BenedictIrwin/ExactVirialCoefficients/blob/main/square-well/B4/b4-square-well-1-to-2.pdf.

