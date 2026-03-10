from __future__ import annotations

from pathlib import Path


PACKAGE_DIR = Path(__file__).resolve().parent
SRC_DIR = PACKAGE_DIR.parent
PROJECT_ROOT = SRC_DIR.parent
MODELS_DIR = PROJECT_ROOT / "models"
RESOURCES_DIR = PROJECT_ROOT / "resources"
MODEL_PATH = MODELS_DIR / "model.pkl"
TFIDF_PATH = MODELS_DIR / "tfidf.pkl"
TRAIN_DATASET_PATH = RESOURCES_DIR / "dataset_avaliacoes_train.csv"
