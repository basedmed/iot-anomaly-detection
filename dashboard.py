import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Dashboard IoT", layout="wide")

st.title("Dashboard IoT - Détection d'anomalies")

# Charger le fichier CSV
df = pd.read_csv("resultats_anomalies.csv")

# Affichage des premières lignes
st.subheader("Aperçu des données")
st.dataframe(df.head(20))

# Graphique de la température
st.subheader("Évolution de la température")
fig1, ax1 = plt.subplots()
ax1.plot(df.index, df["temp_c"])
ax1.set_xlabel("Index")
ax1.set_ylabel("Température (°C)")
ax1.set_title("Température")
st.pyplot(fig1)

# Graphique des anomalies
st.subheader("Anomalies détectées sur la température")
fig2, ax2 = plt.subplots()
colors = df["prediction"].map({1: "blue", -1: "red"})
ax2.scatter(df.index, df["temp_c"], c=colors)
ax2.set_xlabel("Index")
ax2.set_ylabel("Température (°C)")
ax2.set_title("Points rouges = anomalies")
st.pyplot(fig2)

# Tableau final
st.subheader("Dernières valeurs")
st.dataframe(df.tail(20))