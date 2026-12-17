import jax.numpy as np

# Jednotková matice 5x5 prvků se specifikací typu prvků
a = np.eye(5, dtype=np.float16)

print(a)

# Jednotková matice 5x5 prvků se specifikací typu prvků
b = np.eye(5, dtype=np.bfloat16)

print(b)
