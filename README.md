# Machine Learning Experiments

Collection of small machine learning learning projects, each kept as an independent app or workflow.

## Projects

### [NLP-Sentiment-Analysis](./NLP-Sentiment-Analysis)

Portuguese sentiment analysis project with:

- a Streamlit app for CSV upload and sentiment prediction
- committed trained artifacts in `models/`
- a reusable `sentiment_app` package under `src/`

Entry point:

```powershell
streamlit run NLP-Sentiment-Analysis/app.py
```

### [ML-unlabeled-data-model-cluster](./ML-unlabeled-data-model-cluster)

K-means clustering app for assigning uploaded users into marketing interest groups.

Entry point:

```powershell
streamlit run ML-unlabeled-data-model-cluster/app.py
```

## Repository Notes

- This is a multi-project repository, not a single deployable app.
- Each subproject owns its own dependencies and README.
- Model artifacts are committed in-project when needed to keep Streamlit deployment simple.

## Streamlit Deployment

This repository can be deployed from GitHub to Streamlit Community Cloud as a multi-app repo.

For each deployment:

1. Select this repository.
2. Choose the target subproject file as the main file.
3. Use that subproject's `requirements.txt`.

Recommended main files:

- `NLP-Sentiment-Analysis/app.py`
- `ML-unlabeled-data-model-cluster/app.py`
