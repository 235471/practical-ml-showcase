# ML Unlabeled Data Model Cluster

Streamlit app for assigning uploaded records to marketing-interest groups using a trained K-means pipeline.

## Files

```text
.
|-- app.py
|-- requirements.txt
|-- encoder.pkl
|-- scaler.pkl
|-- kmeans_model.pkl
`-- dataset/
```

## Install

```powershell
pip install -r requirements.txt
```

## Run

```powershell
streamlit run app.py
```

## Expected input

Upload a CSV that includes the `sexo` column and the same feature columns used during training.

The app will:

- encode `sexo`
- scale the full feature set
- predict the cluster
- return the original dataset with a new `grupos` column

## Output

- on-screen preview of the first rows
- downloadable CSV with the predicted group for each record

## Deployment

For Streamlit Community Cloud, use:

- main file: `ML-unlabeled-data-model-cluster/app.py`
- dependencies file: `ML-unlabeled-data-model-cluster/requirements.txt`

The `scikit-learn` version is pinned to match the committed `.pkl` artifacts.
