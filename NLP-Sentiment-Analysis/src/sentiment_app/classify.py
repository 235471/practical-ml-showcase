from __future__ import annotations

from functools import lru_cache

import joblib
import pandas as pd

from sentiment_app.data_clean import DEFAULT_OUTPUT_COLUMN, clean_text
from sentiment_app.paths import MODEL_PATH, TFIDF_PATH


@lru_cache(maxsize=1)
def load_artifacts():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model file not found: {MODEL_PATH}")
    if not TFIDF_PATH.exists():
        raise FileNotFoundError(f"TF-IDF file not found: {TFIDF_PATH}")
    model = joblib.load(MODEL_PATH)
    tfidf = joblib.load(TFIDF_PATH)
    return model, tfidf


def classify(
    df: pd.DataFrame,
    text_column: str,
    prediction_column: str = "predict_sentiment",
    confidence_column: str = "predict_confidence",
) -> pd.DataFrame:
    prepared_df = clean_text(df, text_column)
    model, tfidf = load_artifacts()

    features = tfidf.transform(prepared_df[DEFAULT_OUTPUT_COLUMN])
    predictions = model.predict(features)

    result_df = prepared_df.drop(columns=[DEFAULT_OUTPUT_COLUMN])
    result_df[prediction_column] = predictions

    if hasattr(model, "predict_proba"):
        confidence_scores = model.predict_proba(features).max(axis=1)
        result_df[confidence_column] = confidence_scores.round(4)

    return result_df
