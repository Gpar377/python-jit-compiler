import ast
import inspect
import sys
from jit.ir import IRBuilder
from jit.assembler import Assembler, RAX, RCX, RDX, RBX
from jit.executor import JITCompiler

def jit_compile(func):
    """
    Decorator that parses Python functions, builds IR, compiles to x86-64 machine code, 
    and executes directly in memory.
    """
    source = inspect.getsource(func)
    parsed_ast = ast.parse(source)

    builder = IRBuilder()
    builder.visit(parsed_ast)

    asm = Assembler()

    # Windows x64 calling convention:
    # arg1 -> RCX, arg2 -> RDX
    # Linux x64 calling convention:
    # arg1 -> RDI, arg2 -> RSI
    
    if sys.platform == 'win32':
        arg1_reg = RCX
        arg2_reg = RDX
    else:
        arg1_reg = 7 # RDI
        arg2_reg = 6 # RSI

    # Basic instruction mapping to x86-64 machine code
    # We map variables to registers:
    # t1 / arg1 -> RAX (accumulator)
    # t2 / arg2 -> RBX
    
    # Simple compilation pass for arithmetic operations
    asm.emit_mov_reg_reg(RAX, arg1_reg)
    asm.emit_mov_reg_reg(RBX, arg2_reg)

    for instr in builder.instructions:
        if instr.op == 'ADD':
            asm.emit_add_reg_reg(RAX, RBX)
        elif instr.op == 'SUB':
            asm.emit_sub_reg_reg(RAX, RBX)
        elif instr.op == 'MUL':
            asm.emit_imul_reg_reg(RAX, RBX)

    asm.emit_ret()
    machine_code = asm.get_code()

    executor = JITCompiler()
    # Compile and allocate machine code in executable memory page ONCE at decoration time
    ptr = executor.compile_and_allocate(machine_code)

    def wrapper(a, b):
        return executor.run_compiled(ptr, a, b)

    return wrapper
