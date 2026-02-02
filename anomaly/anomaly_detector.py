from pyod.models.iforest import IForest

model = IForest(contamination=0.15)

def score(df):
    model.fit(df)
    return round(model.decision_scores_[0], 2)
