import struct

# x86-64 Register mapping (64-bit integer registers)
RAX = 0
RCX = 1
RDX = 2
RBX = 3
RSP = 4
RBP = 5
RSI = 6
RDI = 7

class Assembler:
    def __init__(self):
        self.code = bytearray()

    def emit(self, *bytes_list):
        for b in bytes_list:
            self.code.append(b)

    def emit_mov_reg_imm64(self, reg, imm):
        # MOV reg, imm64 -> REX.W 0xB8 + reg imm64
        self.emit(0x48, 0xB8 + reg)
        self.code.extend(struct.pack('<q', imm))

    def emit_mov_reg_reg(self, dest_reg, src_reg):
        # MOV dest_reg, src_reg -> REX.W 0x89 ModR/M
        modrm = 0xC0 | (src_reg << 3) | dest_reg
        self.emit(0x48, 0x89, modrm)

    def emit_add_reg_reg(self, dest_reg, src_reg):
        # ADD dest_reg, src_reg -> REX.W 0x01 ModR/M
        modrm = 0xC0 | (src_reg << 3) | dest_reg
        self.emit(0x48, 0x01, modrm)

    def emit_sub_reg_reg(self, dest_reg, src_reg):
        # SUB dest_reg, src_reg -> REX.W 0x29 ModR/M
        modrm = 0xC0 | (src_reg << 3) | dest_reg
        self.emit(0x48, 0x29, modrm)

    def emit_imul_reg_reg(self, dest_reg, src_reg):
        # IMUL dest_reg, src_reg -> REX.W 0x0F 0xAF ModR/M
        modrm = 0xC0 | (dest_reg << 3) | src_reg
        self.emit(0x48, 0x0F, 0xAF, modrm)

    def emit_ret(self):
        # RET -> 0xC3
        self.emit(0xC3)

    def get_code(self):
        return bytes(self.code)
