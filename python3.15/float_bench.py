import sys
from timeit import timeit

ITERATIONS = 20_000_000
REPEATS = 10

def workload():
    x = 1.0
    for _ in range(ITERATIONS):
        x = x * 1.0001
    return x

def main():
    seconds = timeit(workload, number=REPEATS) / REPEATS
    print(f"{seconds:.2f} s")

if __name__ == "__main__":
    main()
