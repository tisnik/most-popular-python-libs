from math import sqrt, pi, inf

import jax.numpy as np

# konverze polí z FP formátu do dalších celočíselných i FP formátů

def array_info(arr):
    print("content: ", arr)
    print("dtype:   ", arr.dtype.name)
    print()


lst = [0.0, 0.5, 1.0, -1.0, 2.0, sqrt(2), pi, inf, 10, 100, 1000, 10000, 100000]

dtypes = [
    np.int2,
    np.int4,
    np.int8,
    np.int16,
    np.uint2,
    np.uint4,
    np.uint8,
    np.uint16,
    np.float16,
    np.bfloat16,
    np.float32,
]

a = np.array(lst)
array_info(a)

for dtype in dtypes:
    b = dtype(a)
    array_info(b)
