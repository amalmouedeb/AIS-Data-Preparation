import pandas as pd

# NETTOYAGE DIRECT DU FICHIER ORIGINAL
fichier = "aisdk-2024-02-04.csv"

print("⚠️  NETTOYAGE DU FICHIER ORIGINAL")
print("🚨 AUCUNE COPIE DE SAUVEGARDE NE SERA CRÉÉE")

df = pd.read_csv(fichier)
print(f"Enregistrements avant: {len(df):,}")

# 1. Supprimer les doublons
df = df.drop_duplicates(subset=['# Timestamp', 'Latitude', 'Longitude'])

# 2. Coordonnées valides
df = df[(df['Latitude'] >= -90) & (df['Latitude'] <= 90)]
df = df[(df['Longitude'] >= -180) & (df['Longitude'] <= 180)]

# 3. SOG valide
df = df[(df['SOG'] >= 5) & (df['SOG'] <= 30)]

# 4. MMSI valide
df['MMSI_str'] = df['MMSI'].astype(str)
df = df[df['MMSI_str'].str.len() == 9]
df = df[~df['MMSI_str'].isin(['0', '12345', '123456789', '000000000', '111111111'])]
df = df[df['MMSI_str'].str.isdigit()]
df['MMSI'] = df['MMSI'].astype(int)
df = df.drop('MMSI_str', axis=1)

# 5. Supprimer les valeurs manquantes
df = df.dropna(subset=['SOG', 'COG'])

# Écraser le fichier original
df.to_csv(fichier, index=False)

print(f"✅ Fichier nettoyé: {len(df):,} enregistrements")