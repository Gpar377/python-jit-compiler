# JIT Compiler for Python Subset
A Just-In-Time (JIT) compiler for a performance-critical subset of Python (arithmetic, conditionals, while/for loops, and function calls). The compiler parses Python AST, translates it into an Intermediate Representation (IR), and dynamically compiles it to executable x86-64 machine code, executing directly in memory.

## Proposed Git Repo Name
`python-jit-compiler`

## Architecture & Scope
*   **Parser & AST Interface:** Utilizing Python's native `ast` module to read target function signatures, variables, and loop bodies.
*   **Intermediate Representation (IR):** A Static Single Assignment (SSA) based or simple linear 3-address-code IR representing calculations.
*   **Code Generation (Assembler):** An encoder translating the IR into raw x86-64 machine instructions (binary bytecode).
*   **Dynamic Execution Engine:** 
    *   Allocating executable memory pages using system calls (`mmap` on Linux/WSL, `VirtualAlloc` on Windows) with read/write/execute (RWX) permissions.
    *   Writing machine code bytes into the page.
    *   Calling the compiled function from Python via function pointers using `ctypes` or `pybind11` wrapper calling conventions.
*   **CPython Benchmark:** A benchmarking script verifying execution speed of complex loops (e.g., Fibonacci, Mandelbrot fractals, Matrix calculations) on the CPython interpreter vs. our custom JIT compiler.

## Target Milestones
1. AST parsing and AST-to-IR translation.
2. In-memory executable page allocation (`mmap`) and execution helper.
3. Assembler encoding arithmetic expressions (e.g., `MOV`, `ADD`, `SUB`, `MUL`, `RET`).
4. Control flow structures (conditionals, jumps, loops).
5. Dynamic stack frame allocation and basic function calls, with CPython benchmarks.
