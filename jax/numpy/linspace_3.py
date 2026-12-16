import jax.numpy as np

# Explicitní určení počtu prvků
# zde explicitně specifikujeme, že výsledný vektor má mít deset prvků
# (tím, že se začíná od nuly, získáme krok 0.11111111...)
a = np.linspace(0, 1, 10)

print(a)
