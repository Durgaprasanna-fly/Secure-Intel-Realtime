from datetime import datetime

risk_log = []

def log(score):
    risk_log.append({"time": datetime.now(), "risk": score})
    return risk_log
