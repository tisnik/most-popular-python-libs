import jax.numpy as np


def array_info(arr):
    print("ndim:    ", arr.ndim)
    print("shape:   ", arr.shape)
    print("dtype:   ", arr.dtype.name)
    print("itemsize:", arr.itemsize)
    print("size:    ", arr.size)
    print()


a = np.array([0, 1, 2, 3], dtype='?')
array_info(a)

b = np.array([0, 1, 2, 3], dtype=np.int8)
array_info(b)

c = np.array([0, 1, 2, 3], dtype=np.int16)
array_info(c)

d = np.array([0, 1, 2, 3], dtype=np.int32)
array_info(d)
