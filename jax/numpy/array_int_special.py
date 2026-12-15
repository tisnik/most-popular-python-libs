import jax.numpy as np


def array_info(arr):
    print("ndim:    ", arr.ndim)
    print("shape:   ", arr.shape)
    print("dtype:   ", arr.dtype.name)
    print("itemsize:", arr.itemsize)
    print("size:    ", arr.size)
    print()


lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

dtypes = [
    np.int2,
    np.int4,
    np.uint2,
    np.uint4,
]

for dtype in dtypes:
    a = np.array(lst, dtype=dtype)
    array_info(a)
