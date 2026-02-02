def compute(severity_class, anomaly):
    base = {0:1, 1:4, 2:7, 3:10}[severity_class]
    return min(10, round(base + anomaly, 2))
