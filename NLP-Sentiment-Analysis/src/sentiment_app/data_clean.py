from __future__ import annotations

import re
import unicodedata

import nltk
import pandas as pd
from nltk.corpus import stopwords


def _ensure_nltk_resource(resource_path: str, download_name: str) -> None:
    try:
        nltk.data.find(resource_path)
    except LookupError:
        nltk.download(download_name, quiet=True)


_ensure_nltk_resource("corpora/stopwords", "stopwords")
_ensure_nltk_resource("stemmers/rslp", "rslp")

STOP_WORDS = set(stopwords.words("portuguese"))
PUNCT_RE = re.compile(r"[^\w\s]")
NUMBERS_RE = re.compile(r"\d+")
DEFAULT_OUTPUT_COLUMN = "clean_eval"


def remove_accents(text: str) -> str:
    normalized_text = unicodedata.normalize("NFD", text)
    return "".join(
        character
        for character in normalized_text
        if unicodedata.category(character) != "Mn"
    )


def clean_text(
    df: pd.DataFrame,
    column: str,
    output_column: str = DEFAULT_OUTPUT_COLUMN,
) -> pd.DataFrame:
    if column not in df.columns:
        available_columns = ", ".join(df.columns.astype(str))
        raise KeyError(
            f"Column '{column}' was not found in the dataset. "
            f"Available columns: {available_columns}"
        )

    stemmer = nltk.RSLPStemmer()

    def process_row(text: object) -> str:
        normalized_text = remove_accents(str(text).lower().strip())
        normalized_text = PUNCT_RE.sub(" ", normalized_text)
        normalized_text = NUMBERS_RE.sub(" ", normalized_text)
        words = [
            stemmer.stem(word)
            for word in normalized_text.split()
            if word and word not in STOP_WORDS
        ]
        return " ".join(words)

    cleaned_df = df.copy()
    cleaned_df[output_column] = cleaned_df[column].fillna("").apply(process_row)
    return cleaned_df
