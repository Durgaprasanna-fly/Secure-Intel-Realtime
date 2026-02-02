from sklearn.metrics import classification_report
import pandas as pd

def metrics(y_true, y_pred):
    return pd.DataFrame(classification_report(y_true, y_pred, output_dict=True)).T
