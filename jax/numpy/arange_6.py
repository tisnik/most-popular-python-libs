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

# Vytvoření pole konstruktorem range
# se specifikací dolní i horní meze i kroku
# Meze ani krok nemusí být celými čísly
a = np.arange(0.0, 1.0, 0.1)

print(a)
