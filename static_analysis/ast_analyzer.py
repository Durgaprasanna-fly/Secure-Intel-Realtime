import ast

class SecurityAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.eval_calls = 0
        self.exec_calls = 0

    def visit_Call(self, node):
        if isinstance(node.func, ast.Name):
            if node.func.id == "eval":
                self.eval_calls += 1
            if node.func.id == "exec":
                self.exec_calls += 1
        self.generic_visit(node)

def analyze(code):
    tree = ast.parse(code)
    analyzer = SecurityAnalyzer()
    analyzer.visit(tree)
    return analyzer.eval_calls, analyzer.exec_calls
