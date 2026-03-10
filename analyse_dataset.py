import pandas as pd
from sklearn.ensemble import IsolationForest
import matplotlib.pyplot as plt

# Charger le dataset
df = pd.read_csv("SOC_IoT_Dataset_Attacks.csv")

print("Aperçu du dataset :")
print(df.head())

# Sélection des colonnes numériques
features = df[["temp_c", "vibration_g", "energy_kw"]]

# Vérifier les valeurs manquantes
print("\nValeurs manquantes :")
print(features.isnull().sum())

# Remplacer les NaN par la moyenne de chaque colonne
features = features.fillna(features.mean())

# Modèle de détection d'anomalies
model = IsolationForest(contamination=0.05, random_state=42)

df["prediction"] = model.fit_predict(features)

# Transformer les résultats
df["status"] = df["prediction"].apply(lambda x: "ANOMALIE" if x == -1 else "NORMAL")

print("\nRésultats :")
print(df[["temp_c", "vibration_g", "energy_kw", "status"]].head())

# Sauvegarder les résultats
df.to_csv("resultats_anomalies.csv", index=False)

# Graphique des anomalies sur la température
plt.figure(figsize=(10, 5))
plt.scatter(df.index, df["temp_c"], c=df["prediction"])
plt.title("Détection d'anomalies sur la température")
plt.xlabel("Index")
plt.ylabel("Température")
plt.show()