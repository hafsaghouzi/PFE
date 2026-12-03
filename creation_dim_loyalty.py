
import pandas as pd

# Lecture des transactions
df_trans = pd.read_csv("Data/Transactions_nettoyé.csv")

# Extraction des valeurs uniques
dim_loyalty = pd.DataFrame()
dim_loyalty["UseLoyaltyCard"] = sorted(
    df_trans["UseLoyaltyCard"].dropna().unique()
)

# Création de la clé primaire
dim_loyalty.insert(0, "Loyalty_Key", range(1, len(dim_loyalty) + 1))

# Exportation
dim_loyalty.to_csv("Data/Data_Warehouse/Dim_Loyalty.csv", index=False)

print("Dim_Loyalty créée avec succès !")
print(dim_loyalty)

