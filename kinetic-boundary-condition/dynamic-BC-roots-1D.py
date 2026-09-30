#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Nov 27 11:44:41 2025

@author: nicolas
"""

import numpy as np
import matplotlib.pyplot as plt
import mpmath as mp

from matplotlib import rc

rc('font', **{'family': 'serif', 'serif': ['Computer Modern']})
plt.rcParams['text.usetex'] = True

f = lambda z: mp.tanh(z) + 1/(z + 1)
g = lambda z: mp.tanh(z) + 1/(z + 1)
# f = lambda z: mp.cosh(z) 
# f = lambda z: 1 - mp.tanh(z)


roots = []
for k in range(-30, 31):
    guess = 1j * k * mp.pi / 2
    try:
        r = mp.findroot(f, guess)
        if all(abs(r - r0) > 1e-6 for r0 in roots):
            roots.append(r)
    except Exception:
        pass

re = [mp.re(r) for r in roots]
im = [mp.im(r) for r in roots]

plt.figure(figsize=(6,6))
plt.scatter(re, im, marker='x', color='#c20014', s=50)
plt.axhline(0, color='black')
plt.axvline(0, color='black')
plt.xlim(-0.1, 0.05)
plt.ylim(-50, 50)
plt.xlabel(r'$\mathrm{Re}\, z$')
plt.ylabel(r'$\mathrm{Im}\, z$')
# plt.title(r'Roots of $\tanh(z) + 1/(z + 1) = 0$')
plt.grid(True)
plt.show()

plt.savefig('roots.pdf', format='pdf', dpi=600, transparent=True)