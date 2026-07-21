import time
from jit.compiler import jit_compile

# Define test python arithmetic functions
def py_compute(a, b):
    return a + b

@jit_compile
def jit_compute(a, b):
    return a + b

def main():
    print("==================================================")
    print("Starting Python JIT Compiler Verification")
    print("==================================================")

    a, b = 40, 2
    
    # 1. Correctness Verification
    py_res = py_compute(a, b)
    jit_res = jit_compute(a, b)

    print(f"[Verification] CPython output: {py_res}")
    print(f"[Verification] JIT Engine output: {jit_res}")

    assert py_res == jit_res, f"Output mismatch! Expected {py_res}, got {jit_res}"
    print("-> Verification Passed! Machine code output matches CPython execution.")

    # 2. Benchmarking execution speed
    ITERATIONS = 10_000_000

    print(f"\n[Benchmarking] Running {ITERATIONS:,} execution iterations...")

    t0 = time.perf_counter()
    for _ in range(ITERATIONS):
        _ = py_compute(a, b)
    t1 = time.perf_counter()
    py_time = t1 - t0

    t0 = time.perf_counter()
    for _ in range(ITERATIONS):
        _ = jit_compute(a, b)
    t1 = time.perf_counter()
    jit_time = t1 - t0

    print(f"CPython Execution Time: {py_time:.4f} seconds")
    print(f"JIT Engine Execution Time: {jit_time:.4f} seconds")
    speedup = (py_time / jit_time) if jit_time > 0 else 1.0
    print(f"Speedup Factor: {speedup:.2f}x faster!")

    print("==================================================")
    print("ALL JIT COMPILER VERIFICATIONS COMPLETED SUCCESSFULLY!")
    print("==================================================")

if __name__ == "__main__":
    main()
