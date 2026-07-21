import sys
import ctypes

# Operating system memory allocation wrappers
if sys.platform == 'win32':
    kernel32 = ctypes.windll.kernel32
    kernel32.VirtualAlloc.restype = ctypes.c_void_p
    kernel32.VirtualAlloc.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_ulong, ctypes.c_ulong]
    
    MEM_COMMIT = 0x1000
    MEM_RESERVE = 0x2000
    PAGE_EXECUTE_READWRITE = 0x40

    def allocate_executable_memory(size):
        ptr = kernel32.VirtualAlloc(None, size, MEM_COMMIT | MEM_RESERVE, PAGE_EXECUTE_READWRITE)
        if not ptr:
            raise MemoryError("VirtualAlloc executable memory allocation failed.")
        return ptr

    def execute_code(ptr, arg1=0, arg2=0):
        # Define C-callable prototype: int64_t func(int64_t, int64_t)
        func_type = ctypes.CFUNCTYPE(ctypes.c_int64, ctypes.c_int64, ctypes.c_int64)
        func = func_type(ptr)
        return func(arg1, arg2)

else:
    import mmap

    def allocate_executable_memory(size):
        # Linux / POSIX mmap allocation with PROT_READ | PROT_WRITE | PROT_EXEC
        mem = mmap.mmap(-1, size, prot=mmap.PROT_READ | mmap.PROT_WRITE | mmap.PROT_EXEC)
        # Obtain memory address via ctypes pointer
        ptr = ctypes.cast(ctypes.c_char_p.from_buffer(mem), ctypes.c_void_p).value
        return ptr, mem

    def execute_code(ptr, arg1=0, arg2=0):
        func_type = ctypes.CFUNCTYPE(ctypes.c_int64, ctypes.c_int64, ctypes.c_int64)
        func = func_type(ptr)
        return func(arg1, arg2)

class JITCompiler:
    def __init__(self):
        pass

    def compile_and_allocate(self, machine_code):
        size = len(machine_code)
        ptr = allocate_executable_memory(size)
        ctypes.memmove(ptr, machine_code, size)
        return ptr

    def run_compiled(self, ptr, arg1=0, arg2=0):
        return execute_code(ptr, arg1, arg2)

    def compile_and_run(self, machine_code, arg1=0, arg2=0):
        ptr = self.compile_and_allocate(machine_code)
        return self.run_compiled(ptr, arg1, arg2)
