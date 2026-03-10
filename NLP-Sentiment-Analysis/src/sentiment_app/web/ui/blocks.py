from __future__ import annotations

import pandas as pd
import streamlit as st


def render_hero() -> None:
    st.markdown(
        """
        <div class="hero-card">
            <div class="eyebrow">CSV Sentiment Workflow</div>
            <div class="hero-title">Upload reviews, classify sentiment, download results</div>
            <div class="hero-copy">
                This app runs the trained sentiment model over a CSV file, appends the
                predicted label as <code>predict_sentiment</code>, and includes a
                confidence score when the classifier exposes probabilities.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_panel() -> None:
    st.markdown('<div class="panel-card">', unsafe_allow_html=True)


def close_panel() -> None:
    st.markdown("</div>", unsafe_allow_html=True)


def render_file_snapshot(file_name: str, file_size_bytes: int, dataframe: pd.DataFrame) -> None:
    file_size_kb = file_size_bytes / 1024
    st.markdown(
        f"""
        <div class="stat-grid">
            <div class="stat-card">
                <div class="stat-label">File</div>
                <div class="stat-value">{file_name}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Size</div>
                <div class="stat-value">{file_size_kb:.1f} KB</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Rows</div>
                <div class="stat-value">{len(dataframe):,}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Columns</div>
                <div class="stat-value">{len(dataframe.columns)}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_output_expectations() -> None:
    st.subheader("Expected output")
    st.write(
        """
        The classifier will:
        - preserve the original columns
        - append `predict_sentiment`
        - append `predict_confidence` when available
        """
    )
