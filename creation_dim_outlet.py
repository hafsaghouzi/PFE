
import pandas as pd

# Lecture des transactions
df_trans = pd.read_csv("Data/Transactions_nettoyé.csv")

# Extraction des outlets uniques
dim_outlet = pd.DataFrame()
dim_outlet["Outlet"] = sorted(df_trans["Outlet"].dropna().unique())

# Création de la clé primaire
dim_outlet.insert(0, "Outlet_Key", range(1, len(dim_outlet) + 1))

# Exportation
dim_outlet.to_csv("Data/Data_Warehouse/Dim_Outlet.csv", index=False)

print("Dim_Outlet créée avec succès !")
print(dim_outlet)

