import ast

def cyclomatic_complexity(code):
    tree = ast.parse(code)
    complexity = 1
    for node in ast.walk(tree):
        if isinstance(node, (ast.If, ast.For, ast.While, ast.Try)):
            complexity += 1
    return complexity
