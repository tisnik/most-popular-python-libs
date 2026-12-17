import jax.numpy as np

# konverze polí, základní celočíselné varianty a běžné FP formáty

def array_info(arr):
    print("content: ", arr)
    print("dtype:   ", arr.dtype.name)
    print()


lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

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
