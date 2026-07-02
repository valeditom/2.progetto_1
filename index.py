import pandas as pd
import numpy as np

# Creazione dataset con valori random
np.random.seed(20)

data = {
    "Data": pd.date_range("2026-06-01", periods=50, freq="D"),
    "Prodotto": np.random.choice(["P1", "P2", "P3", "P4"], size=50),
    "Vendite": np.random.randint(1, 100, size=50),
    "Prezzo": np.random.uniform(10, 500, size=50).round(2)
}

### Parte 1 ###

# Creare il dataframe con Pandas
df = pd.DataFrame(data)

# Inserimento di alcuni valori mancanti
df.loc[np.random.choice(df.index, 5), "Vendite"] = np.nan

# Inserimento di alcuni valori duplicati
duplicati = df.sample(5)
df = pd.concat([df, duplicati], ignore_index=True)

# Visualizzare le prime 5 righe
print(df.head())

# Visualizzare le informazioni
print(df.info())

# Visualizzare le statistiche veloci
print(df.describe())

### Parte 2 ###

# Calcolo la media delle vendite
media_vendite = df["Vendite"].mean()

# Sostituisco i valori mancati con la media
df["Vendite"] = df["Vendite"].fillna(media_vendite)
print(df["Vendite"])
# Elimino tutte le righe duplicate
df = df.drop_duplicates()

# Verifico i tipi di dati
print(df.dtypes)

# Modifico prodotto in category e vendite in float32 e prezzo in float32
df["Data"] = pd.to_datetime(df["Data"])
df["Prodotto"] = df["Prodotto"].astype("category")
df["Vendite"] = df["Vendite"].astype("float32")
df["Prezzo"] = df["Prezzo"].astype("float32")

# Verifico i tipi di dati dopo la modifica
print(df.dtypes)

### Parte 3 ###

# Vendite totali per prodotto
vendite_totali = df.groupby("Prodotto")["Vendite"].sum()
print(vendite_totali)

# Prodotto più venduto
prod_piu_venduto = vendite_totali.idxmax()
num_vendite_max = vendite_totali.max()
print(f"Il prodotto più venduto è: { prod_piu_venduto } ({ num_vendite_max })")

# Prodotto meno venduto
prod_meno_venduto = vendite_totali.idxmin()
num_vendite_min = vendite_totali.min()
print(f"Il prodotto meno venduto è: { prod_meno_venduto } ({ num_vendite_min })")

# Media vendite per ogni giorno
media_vendite_per_giorno = df.groupby("Data")["Vendite"].mean()
print(media_vendite_per_giorno)

# Media vendite giornaliere
media_vendite_giornaliere = df.groupby("Data")["Vendite"].sum().mean()
print(media_vendite_giornaliere)