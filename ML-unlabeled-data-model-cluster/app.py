from __future__ import annotations

from io import BytesIO, StringIO
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent
ENCODER_PATH = BASE_DIR / "encoder.pkl"
SCALER_PATH = BASE_DIR / "scaler.pkl"
MODEL_PATH = BASE_DIR / "kmeans_model.pkl"
EXPECTED_SEX_COLUMN = "sexo"


encoder = joblib.load(ENCODER_PATH)
scaler = joblib.load(SCALER_PATH)
kmeans = joblib.load(MODEL_PATH)


def load_uploaded_csv(uploaded_file) -> pd.DataFrame:
    raw_bytes = uploaded_file.getvalue()
    try:
        return pd.read_csv(StringIO(raw_bytes.decode("utf-8")))
    except UnicodeDecodeError:
        return pd.read_csv(BytesIO(raw_bytes), encoding="latin-1")


def processar_prever(df: pd.DataFrame):
    if EXPECTED_SEX_COLUMN not in df.columns:
        raise KeyError(
            "A coluna 'sexo' e obrigatoria para gerar os grupos de interesse."
        )

    encoded_sexo = encoder.transform(df[[EXPECTED_SEX_COLUMN]])
    encoded_df = pd.DataFrame(
        encoded_sexo,
        columns=encoder.get_feature_names_out([EXPECTED_SEX_COLUMN]),
        index=df.index,
    )
    dados = pd.concat([df.drop(EXPECTED_SEX_COLUMN, axis=1), encoded_df], axis=1)
    dados_escalados = scaler.transform(dados)
    return kmeans.predict(dados_escalados)


def main() -> None:
    st.set_page_config(
        page_title="Grupos de Interesse",
        page_icon="📊",
        layout="wide",
    )

    st.title("Grupos de interesse para marketing")
    st.write(
        """
        Neste projeto, aplicamos K-means para identificar agrupamentos de interesses
        e ajudar a direcionar campanhas de marketing de forma mais eficaz.
        """
    )

    uploaded_file = st.file_uploader(
        "Escolha um arquivo CSV para realizar a previsao",
        type="csv",
    )

    if uploaded_file is None:
        st.info("Envie um CSV para classificar os registros nos grupos previstos.")
        return

    try:
        df = load_uploaded_csv(uploaded_file)
    except Exception as exc:
        st.error(f"Nao foi possivel ler o arquivo CSV: {exc}")
        st.stop()

    st.caption(
        f"Arquivo: {uploaded_file.name} | Linhas: {len(df):,} | Colunas: {len(df.columns)}"
    )

    st.write(
        """
        ### Descricao dos grupos
        - **Grupo 0**: publico jovem com forte interesse em moda, musica e aparencia.
        - **Grupo 1**: publico mais associado a esportes e interesses culturais.
        - **Grupo 2**: perfil mais equilibrado, com foco em musica, danca e moda.
        """
    )

    try:
        cluster = processar_prever(df)
    except Exception as exc:
        st.error(f"Falha ao gerar os grupos: {exc}")
        st.stop()

    result_df = df.copy()
    result_df.insert(0, "grupos", cluster)

    st.write("Visualizacao dos resultados (10 primeiros registros):")
    st.dataframe(result_df.head(10), use_container_width=True)

    csv_output = result_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Baixar resultados completos",
        data=csv_output,
        file_name="grupos_interesse.csv",
        mime="text/csv",
    )


if __name__ == "__main__":
    main()
