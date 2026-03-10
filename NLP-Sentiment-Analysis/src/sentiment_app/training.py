from __future__ import annotations

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

from sentiment_app.data_clean import DEFAULT_OUTPUT_COLUMN, clean_text
from sentiment_app.paths import MODEL_PATH, TFIDF_PATH, TRAIN_DATASET_PATH


def train_tfidf_ngrams(
    df: pd.DataFrame,
    text_column: str,
    label_column: str,
    max_features: int = 1000,
):
    prepared_df = clean_text(df, text_column)
    tfidf = TfidfVectorizer(
        lowercase=False,
        max_features=max_features,
        ngram_range=(1, 2),
    )
    model = LogisticRegression(max_iter=1000)

    features = tfidf.fit_transform(prepared_df[DEFAULT_OUTPUT_COLUMN])
    labels = prepared_df[label_column]

    X_train, X_test, y_train, y_test = train_test_split(
        features,
        labels,
        test_size=0.25,
        random_state=4978,
        stratify=labels,
    )

    model.fit(X_train, y_train)
    accuracy = model.score(X_test, y_test)
    return model, tfidf, accuracy


def save_model(model, filename) -> None:
    filename.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, filename)


def main() -> None:
    dataset = pd.read_csv(TRAIN_DATASET_PATH)
    model, tfidf, accuracy = train_tfidf_ngrams(
        dataset,
        text_column="avaliacao",
        label_column="sentimento",
        max_features=1000,
    )
    save_model(model, MODEL_PATH)
    save_model(tfidf, TFIDF_PATH)
    print(f"Accuracy with 1000 features plus ngrams: {accuracy * 100:.2f}%")


if __name__ == "__main__":
    main()
