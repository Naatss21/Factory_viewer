from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Maintenance prédictive", layout="wide")
st.title("Maintenance prédictive")

BASE_DIR = Path(__file__).resolve().parent


@st.cache_data
def load_data():
    df = pd.read_csv(BASE_DIR / "data" / "ai4i2020.csv")
    return df.rename(columns={
        "Air temperature [K]": "air_temp",
        "Process temperature [K]": "processus_temp",
        "Rotational speed [rpm]": "rpm",
        "Torque [Nm]": "torque",
        "Tool wear [min]": "tool_wear",
        "Machine failure": "failure",
    })


df = load_data()

# Indicateurs clés
col1, col2, col3, col4 = st.columns(4)
col1.metric("Lignes", f"{df.shape[0]:,}")
col2.metric("Colonnes", df.shape[1])
col3.metric("Taux de défaillance", f"{df['failure'].mean():.2%}")
col4.metric("Doublons", int(df.duplicated().sum()))

st.subheader("Aperçu des données")
st.dataframe(df.head(20))

st.subheader("Statistiques descriptives")
st.dataframe(df.describe())

left, right = st.columns(2)
with left:
    st.subheader("Valeurs manquantes")
    st.dataframe(df.isna().sum().rename("manquantes"))
with right:
    st.subheader("Répartition par type de machine")
    st.bar_chart(df["Type"].value_counts())