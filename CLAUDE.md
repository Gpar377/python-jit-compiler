# Claude Code Guidelines - Python JIT Compiler

## Project Overview
This repository contains a Just-In-Time (JIT) compiler translating a subset of Python AST into raw x86-64 machine code executing in memory pages.

## Technology Stack
*   **Python 3.10+** (AST parsing, AST extraction)
*   **C++17** (Machine code assembler, memory allocator, execution engine)
*   **System APIs:** `mmap` / `mprotect` (Linux), `VirtualAlloc` (Windows)

## Coding Standards & Conventions
*   Isolate memory mapping logic: allocate pages as Read-Write (RW) first, write the machine instructions, then call `mprotect` to convert permissions to Read-Execute (RX) before executing. Avoid keeping pages as Read-Write-Execute (RWX) to maintain system safety.
*   Document x86-64 registers allocations (e.g., RAX for return values, RDI/RSI/RDX/RCX for arguments following the System V AMD64 ABI).
*   Add structured tests that compare the JIT execution results directly with standard Python execution.

## Workflow Rules & Commands
*   **Build Assembly Extensions:** `cmake -B build && cmake --build build`
*   **Run JIT Tests:** `pytest tests/`
*   **Run Microbenchmarks:** `python scripts/bench.py`
