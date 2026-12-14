from math import sqrt, pi, inf

import jax.numpy as np


def array_as_bytes(arr):
    print(arr.tobytes().hex(" "))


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
    array_as_bytes(a)
