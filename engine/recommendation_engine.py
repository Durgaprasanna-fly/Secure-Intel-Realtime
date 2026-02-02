def recommend(f):
    fixes = []
    if f["eval_cnt"]:
        fixes.append("Remove eval() and use safe parsing.")
    if f["secret_cnt"]:
        fixes.append("Store secrets in environment variables.")
    if f["crypto_strength"] < 3:
        fixes.append("Replace weak cryptography.")
    if f["sql_patterns"]:
        fixes.append("Use parameterized SQL queries.")
    return fixes
