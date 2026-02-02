import shap
import numpy as np

def explain(model, df, predicted_class):
    """
    SHAP explainability using KernelExplainer
    (robust fix for XGBoost multiclass base_score bug)
    """

    # Prediction function returning probabilities
    def predict_fn(x):
        return model.predict_proba(x)

    # Use a small background dataset (single row is fine here)
    background = df.copy()

    explainer = shap.KernelExplainer(predict_fn, background)

    shap_values = explainer.shap_values(df)

    # Multiclass → select predicted class
    if isinstance(shap_values, list):
        shap_values = shap_values[predicted_class]

    return shap_values
