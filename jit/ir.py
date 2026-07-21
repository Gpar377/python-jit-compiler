import ast

class Instruction:
    def __init__(self, op, dest=None, arg1=None, arg2=None):
        self.op = op       # 'LOAD_CONST', 'LOAD_VAR', 'STORE_VAR', 'ADD', 'SUB', 'MUL', 'COMPARE', 'JUMP_IF_FALSE', 'JUMP', 'LABEL', 'RETURN'
        self.dest = dest
        self.arg1 = arg1
        self.arg2 = arg2

    def __repr__(self):
        if self.op == 'LABEL':
            return f"{self.arg1}:"
        elif self.op in ('JUMP', 'JUMP_IF_FALSE'):
            return f"  {self.op} -> {self.arg1} (cond: {self.dest})"
        elif self.op == 'RETURN':
            return f"  RETURN {self.arg1}"
        elif self.arg2 is not None:
            return f"  {self.dest} = {self.op} {self.arg1}, {self.arg2}"
        elif self.arg1 is not None:
            return f"  {self.dest} = {self.op} {self.arg1}"
        else:
            return f"  {self.dest} = {self.op}"

class IRBuilder(ast.NodeVisitor):
    def __init__(self):
        self.instructions = []
        self.temp_counter = 0
        self.label_counter = 0
        self.var_map = {}

    def new_temp(self):
        self.temp_counter += 1
        return f"t{self.temp_counter}"

    def new_label(self):
        self.label_counter += 1
        return f"L{self.label_counter}"

    def visit_FunctionDef(self, node):
        # Record function parameter names
        for arg in node.args.args:
            self.var_map[arg.arg] = arg.arg
        self.generic_visit(node)

    def visit_Assign(self, node):
        target = node.targets[0].id
        self.var_map[target] = target
        val_temp = self.visit(node.value)
        self.instructions.append(Instruction('STORE_VAR', dest=target, arg1=val_temp))

    def visit_Constant(self, node):
        temp = self.new_temp()
        self.instructions.append(Instruction('LOAD_CONST', dest=temp, arg1=node.value))
        return temp

    def visit_Name(self, node):
        temp = self.new_temp()
        self.instructions.append(Instruction('LOAD_VAR', dest=temp, arg1=node.id))
        return temp

    def visit_BinOp(self, node):
        left = self.visit(node.left)
        right = self.visit(node.right)
        temp = self.new_temp()
        
        op_type = type(node.op)
        if op_type == ast.Add:
            op_code = 'ADD'
        elif op_type == ast.Sub:
            op_code = 'SUB'
        elif op_type == ast.Mult:
            op_code = 'MUL'
        else:
            raise NotImplementedError(f"Unsupported binary operator: {op_type}")

        self.instructions.append(Instruction(op_code, dest=temp, arg1=left, arg2=right))
        return temp

    def visit_Return(self, node):
        val_temp = self.visit(node.value)
        self.instructions.append(Instruction('RETURN', arg1=val_temp))

    def visit_While(self, node):
        start_label = self.new_label()
        end_label = self.new_label()

        self.instructions.append(Instruction('LABEL', arg1=start_label))
        cond_temp = self.visit(node.test)
        self.instructions.append(Instruction('JUMP_IF_FALSE', dest=cond_temp, arg1=end_label))

        for stmt in node.body:
            self.visit(stmt)

        self.instructions.append(Instruction('JUMP', arg1=start_label))
        self.instructions.append(Instruction('LABEL', arg1=end_label))

    def visit_Compare(self, node):
        left = self.visit(node.left)
        right = self.visit(node.comparators[0])
        temp = self.new_temp()

        op_type = type(node.ops[0])
        if op_type == ast.Lt:
            op_code = 'CMP_LT'
        elif op_type == ast.Gt:
            op_code = 'CMP_GT'
        elif op_type == ast.Eq:
            op_code = 'CMP_EQ'
        else:
            raise NotImplementedError(f"Unsupported comparison operator: {op_type}")

        self.instructions.append(Instruction(op_code, dest=temp, arg1=left, arg2=right))
        return temp
