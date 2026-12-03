
import pandas as pd
import os

# Lecture de la table Products nettoyée
df_prod = pd.read_csv("Data/Products_nettoyé.csv")

# Sélection des colonnes nécessaires
dim_product = df_prod[
    ["ProductId", "ProductName", "Variant", "Category", "Price"]
].copy()

# Création de la clé primaire
dim_product.insert(
    0,
    "Product_Key",
    range(1, len(dim_product) + 1)
)

# Création du dossier Data_Warehouse
os.makedirs("Data/Data_Warehouse", exist_ok=True)

# Exportation de la dimension
dim_product.to_csv(
    "Data/Data_Warehouse/Dim_Product.csv",
    index=False
)

# Affichage du résultat
print("Dimension Product créée avec succès !")
print(dim_product.head())
print("Nombre de lignes :", len(dim_product))

