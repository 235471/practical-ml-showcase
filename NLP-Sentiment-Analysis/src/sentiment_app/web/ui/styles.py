from __future__ import annotations

import streamlit as st


APP_TITLE = "Sentiment CSV Classifier"
APP_ICON = "🤖"


BASE_STYLES = """
<style>
    :root {
        --app-text: #1f2a2e;
        --app-muted: #4c5d63;
        --app-accent: #9c4f21;
        --app-card: rgba(255, 250, 241, 0.84);
        --app-border: rgba(31, 42, 46, 0.08);
        --app-shadow: 0 14px 30px rgba(31, 42, 46, 0.08);
    }

    .stApp {
        background:
            radial-gradient(circle at top left, rgba(247, 193, 119, 0.32), transparent 26%),
            radial-gradient(circle at bottom right, rgba(19, 119, 128, 0.22), transparent 30%),
            linear-gradient(135deg, #f7f2e8 0%, #edf1ec 48%, #dfe8ea 100%);
        color: var(--app-text);
        font-family: "Trebuchet MS", "Segoe UI", sans-serif;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1200px;
    }

    .hero-card,
    .panel-card,
    .stat-card {
        background: var(--app-card);
        border: 1px solid var(--app-border);
        border-radius: 24px;
        padding: 1.25rem 1.4rem;
        box-shadow: var(--app-shadow);
        backdrop-filter: blur(8px);
    }

    .hero-card {
        margin-bottom: 1rem;
    }

    .stat-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
        gap: 0.9rem;
        margin: 1rem 0 1.1rem;
    }

    .stat-label {
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 0.08rem;
        color: var(--app-accent);
        margin-bottom: 0.35rem;
    }

    .stat-value {
        color: var(--app-text);
        font-size: 1.05rem;
        font-weight: 700;
        word-break: break-word;
    }

    .eyebrow {
        letter-spacing: 0.12rem;
        text-transform: uppercase;
        font-size: 0.8rem;
        color: var(--app-accent);
        margin-bottom: 0.3rem;
    }

    .hero-title {
        font-family: Georgia, "Times New Roman", serif;
        font-size: clamp(2rem, 4vw, 3.5rem);
        line-height: 1;
        margin-bottom: 0.6rem;
        color: #102024;
    }

    .hero-copy {
        font-size: 1rem;
        line-height: 1.6;
        color: #324247;
        max-width: 60rem;
    }

    .stApp p,
    .stApp li,
    .stApp label,
    .stApp small,
    .stApp .stMarkdown,
    .stApp .stCaption,
    .stApp [data-testid="stWidgetLabel"],
    .stApp [data-testid="stFileUploader"] section,
    .stApp [data-testid="stFileUploader"] small,
    .stApp [data-testid="stFileUploader"] label,
    .stApp [data-testid="stFileUploaderFileName"],
    .stApp [data-testid="stSelectbox"] label,
    .stApp [data-baseweb="select"] *,
    .stApp [data-testid="stFileUploaderDropzoneInstructions"] * {
        color: var(--app-text) !important;
    }

    .stApp [data-testid="stFileUploader"] button,
    .stApp [data-testid="stDownloadButton"] button,
    .stApp [data-testid="stBaseButton-primary"] {
        color: #ffffff !important;
    }

    .stApp [data-baseweb="select"] > div,
    .stApp [data-testid="stFileUploader"] section {
        background: rgba(255, 255, 255, 0.55);
        border-radius: 16px;
    }
</style>
"""


def render_global_styles() -> None:
    st.markdown(BASE_STYLES, unsafe_allow_html=True)
