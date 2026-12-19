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

# Konstrukce pole se specifikací typů prvků
l = [10000, 20000, 30000, 40000, 50000, 60000, 70000]
a = np.array(l, dtype="f")

print(a)
