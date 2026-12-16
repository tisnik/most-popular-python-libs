from math import sqrt, pi, inf

import jax.numpy as np


def array_as_bytes(dtype, arr):
    # pouze jméno typu bez uvedení balíčku
    dtypes = str(dtype)
    dtypes = dtypes[dtypes.rfind(".")+1:-2]
    print(f"{dtypes:20}", arr.tobytes().hex(" "))


lst = [0.0, 0.5, 1.0, -1.0, 2.0, sqrt(2), pi, inf]

dtypes = [
    np.float32,
    np.float16,
    np.bfloat16,
    np.float8_e3m4,
    np.float8_e4m3,
    np.float8_e4m3b11fnuz,
    np.float8_e4m3fn,
    np.float8_e4m3fnuz,
    np.float8_e5m2,
    np.float8_e5m2fnuz,
    np.float8_e8m0fnu,
]

for dtype in dtypes:
    a = np.array(lst, dtype=dtype)
    array_as_bytes(dtype, a)
