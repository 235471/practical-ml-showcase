# Sentiment CSV Classifier

Streamlit-first app and reusable inference package for Portuguese sentiment classification.

## Project layout

```text
.
|-- app.py
|-- pyproject.toml
|-- scripts/
|   `-- train_model.py
|-- models/
|-- resources/
`-- src/sentiment_app/
```

The implementation lives under `src/sentiment_app/`. The only root entrypoint is `app.py`.

## Install runtime dependencies

```powershell
pip install -r requirements.txt
```

This runtime set is intentionally small and only covers:

- the Streamlit UI
- CSV loading
- text cleaning
- loading the trained classifier
- running `classify()`

## Install the package for Python imports

```powershell
pip install -e .
```

This enables the documented import path:

```python
from sentiment_app.classify import classify
```

## Run the app

```powershell
streamlit run app.py
```

## Run classification from Python

```python
import pandas as pd
from sentiment_app.classify import classify

df = pd.read_csv("resources/analysis.csv")
result = classify(df, "avaliacao")
print(result.head())
```

## Retrain the model

```powershell
python scripts/train_model.py
```

## Notes

- Saved artifacts are expected in `models/model.pkl` and `models/tfidf.pkl`.
- Training data is expected in `resources/dataset_avaliacoes_train.csv`.
- NLTK will download `stopwords` and `rslp` automatically if missing.
- Root-level imports like `from classify import classify` are intentionally not supported.
