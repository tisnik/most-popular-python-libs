"""Benchmark floating-point calculations by rendering the Mandelbrot set."""

import struct
from time import perf_counter
from typing import Final

from palette_mandmap import palette

WIDTH: Final[int] = 1024
HEIGHT: Final[int] = 1024
MAXITER: Final[int] = 256

X_MIN: Final[float] = -2.0
X_MAX: Final[float] = 1.0
Y_MIN: Final[float] = -1.5
Y_MAX: Final[float] = 1.5


def write_bitmap(
    width: int, height: int, pixel_data: bytes | bytearray, filename: str
) -> None:
    """Write pixel data to a 24-bit BMP file."""
    # BMP file header + BITMAPINFOHEADER + pixel data
    file_size = 14 + 40 + len(pixel_data)

    with open(filename, "wb") as f:
        # BMP file header
        f.write(struct.pack("<2sIHHI", b"BM", file_size, 0, 0, 54))

        # BITMAPINFOHEADER
        f.write(
            struct.pack(
                "<IiiHHIIiiII",
                40,
                width,
                height,
                1,
                24,
                0,
                len(pixel_data),
                2835,
                2835,
                0,
                0,
            )
        )

        f.write(pixel_data)


def mandelbrot(cx: float, cy: float, maxiter: int) -> int:
    """Calculate number of iterations for given complex number to escape from set."""
    c = complex(cx, cy)
    z: complex = 0
    for i in range(maxiter):
        if abs(z) > 4.0:
            return i
        z = z * z + c
    return 0


def render_mandelbrot(width: int, height: int, maxiter: int) -> bytearray:
    """Render the Mandelbrot set as padded BMP pixel data."""
    # BMP rows must be aligned to 4-byte boundaries.
    row_size = (width * 3 + 3) & ~3
    pixel_data = bytearray()

    stepx = (X_MAX - X_MIN) / width
    stepy = (Y_MAX - Y_MIN) / height

    y1 = Y_MIN
    for _ in range(height):
        row = bytearray()
        x1 = X_MIN
        for _ in range(width):
            i = mandelbrot(x1, y1, maxiter)
            i = 3 * i % 256
            red = palette[i][0]
            green = palette[i][1]
            blue = palette[i][2]
            row.extend((blue, green, red))
            x1 += stepx
        y1 += stepy

        # Pad the row if its length is not a multiple of four bytes.
        row.extend(b"\x00" * (row_size - len(row)))
        pixel_data.extend(row)
    return pixel_data


def benchmark(width: int, height: int, maxiter: int, filename: str) -> None:
    """Render and write a bitmap for the given benchmark parameters."""
    pixel_data = render_mandelbrot(width, height, maxiter)
    write_bitmap(width, height, pixel_data, filename)


def main() -> None:
    """Run the benchmark and print the elapsed time."""
    t1 = perf_counter()

    benchmark(WIDTH, HEIGHT, MAXITER, "mandelbrot.bmp")

    t2 = perf_counter()

    print(f"Total time: {t2-t1} seconds")


main()
