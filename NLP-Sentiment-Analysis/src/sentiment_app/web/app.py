from __future__ import annotations

from io import BytesIO, StringIO

import pandas as pd
import streamlit as st

from sentiment_app.classify import classify
from sentiment_app.web.ui.blocks import (
    close_panel,
    render_file_snapshot,
    render_hero,
    render_output_expectations,
    render_panel,
)
from sentiment_app.web.ui.styles import APP_ICON, APP_TITLE, render_global_styles


def load_uploaded_csv(uploaded_file) -> pd.DataFrame:
    raw_bytes = uploaded_file.getvalue()
    try:
        decoded_text = raw_bytes.decode("utf-8")
        return pd.read_csv(StringIO(decoded_text))
    except UnicodeDecodeError:
        return pd.read_csv(BytesIO(raw_bytes), encoding="latin-1")


def render_app() -> None:
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon=APP_ICON,
        layout="wide",
    )

    render_global_styles()
    render_hero()

    uploaded_file = st.file_uploader(
        "Upload a CSV file",
        type="csv",
        help="UTF-8 and Latin-1 encoded CSV files are supported.",
    )

    if uploaded_file is None:
        st.info("Upload a CSV file to inspect it, classify the text column, and download the result.")
        return

    try:
        dataframe = load_uploaded_csv(uploaded_file)
    except Exception as exc:
        st.error(f"Could not read the CSV file: {exc}")
        st.stop()

    render_file_snapshot(uploaded_file.name, len(uploaded_file.getvalue()), dataframe)

    left_column, right_column = st.columns([1.2, 1], gap="large")

    with left_column:
        render_panel()
        st.subheader("Dataset")
        text_column = st.selectbox(
            "Choose the column that contains the text to classify",
            options=list(dataframe.columns),
            help="The selected column will be passed into classify().",
        )
        run_classification = st.button("Run sentiment classification", type="primary")
        st.dataframe(dataframe.head(10), use_container_width=True)
        close_panel()

    with right_column:
        render_panel()
        render_output_expectations()
        close_panel()

    if not run_classification:
        st.info("Choose the text column and run the classification to generate predictions.")
        return

    try:
        classified_df = classify(dataframe, text_column)
    except Exception as exc:
        st.error(f"Classification failed: {exc}")
        st.stop()

    metrics_column, preview_column = st.columns([0.85, 1.15], gap="large")

    with metrics_column:
        render_panel()
        st.subheader("Prediction summary")
        sentiment_counts = (
            classified_df["predict_sentiment"].value_counts().rename_axis("sentiment")
        )
        st.dataframe(
            sentiment_counts.reset_index(name="count"),
            use_container_width=True,
            hide_index=True,
        )
        st.bar_chart(sentiment_counts)
        close_panel()

    with preview_column:
        render_panel()
        st.subheader("Classified dataset")
        st.dataframe(classified_df.head(20), use_container_width=True)
        csv_output = classified_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="Download classified CSV",
            data=csv_output,
            file_name="classified_sentiment.csv",
            mime="text/csv",
        )
        close_panel()
