"""Exact B4 of the square-well fluid for 1 < lambda < 2, from the formulas in this folder.

    python b4.py 1.5        coefficients of x**0 ... x**6 in B4/b0**3 at lambda = 1.5
    python b4.py 1.5 2.0    B4/b0**3 at lambda = 1.5 and reduced temperature kT/eps = 2

sigma = 1, b0 = 2*pi*sigma**3/3, x = exp(eps/kT) - 1. Needs sympy and mpmath."""
import json, sys
from pathlib import Path
import mpmath as mp
import sympy as sp

mp.mp.dps = 30
L = sp.Symbol('L', positive=True)
data = json.loads((Path(__file__).parent / 'b4_coefficients.json').read_text())


def coefficients(lam):
    lam = mp.mpf(lam)
    for piece in data['pieces']:
        if mp.mpf(sp.N(sp.sympify(piece['from']), 40)) <= lam <= mp.mpf(sp.N(sp.sympify(piece['to']), 40)):
            return [mp.re(sp.lambdify(L, sp.sympify(c, locals={'L': L}), 'mpmath')(lam)) for c in piece['x_powers']]
    raise ValueError('lambda must lie in [1, 2]')


if __name__ == '__main__':
    c = coefficients(sys.argv[1])
    if len(sys.argv) > 2:
        x = mp.exp(1 / mp.mpf(sys.argv[2])) - 1
        print(mp.nstr(sum(ck * x**k for k, ck in enumerate(c)), 20))
    else:
        for k, ck in enumerate(c):
            print(k, mp.nstr(ck, 20))

