#
# Použito v článku:
#
# Python a knihovna JAX: jedna z cest do světů ML, AI a HPC
# https://www.root.cz/clanky/python-a-knihovna-jax-jedna-z-cest-do-svetu-ml-ai-a-hpc/
#
# Součást seriálu:
#
# Moderní trendy v Pythonu
# https://www.root.cz/serialy/moderni-trendy-v-pythonu/
#

import jax.numpy as np

# Trojrozměrné pole s prvky typu `int`
a = np.ones((3, 4, 5), dtype=int)

print(a)
