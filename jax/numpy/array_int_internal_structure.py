import jax.numpy as np


def array_as_bytes(arr):
    print(arr.tobytes().hex(" "))


lst = [0, 1, 2, 3]

dtypes = [
    np.bool,
    np.int2,
    np.int4,
    np.int8,
    np.int16,
    np.int32,
]

for dtype in dtypes:
    a = np.array(lst, dtype=dtype)
    array_as_bytes(a)
