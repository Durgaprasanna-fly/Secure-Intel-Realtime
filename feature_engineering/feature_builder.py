import re, math
from static_analysis.ast_analyzer import analyze
from static_analysis.complexity import cyclomatic_complexity

def entropy(text):
    if not text:
        return 0
    probs = [text.count(c) / len(text) for c in set(text)]
    return -sum(p * math.log2(p) for p in probs)

def build_features(code):
    eval_cnt, exec_cnt = analyze(code)

    return {
        "eval_cnt": eval_cnt,
        "exec_cnt": exec_cnt,
        "secret_cnt": len(re.findall(r"(API_KEY|PASSWORD|SECRET)", code)),
        "crypto_strength": 1 if "md5" in code else 2 if "sha1" in code else 4,
        "sql_patterns": code.count("SELECT"),
        "entropy_score": entropy(code[:300]),
        "dependency_risk": 7,
        "code_complexity": cyclomatic_complexity(code),
        "cvss": 8.0
    }
