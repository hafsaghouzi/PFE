
import pandas as pd

# Lecture des transactions
df_trans = pd.read_csv("Data/Transactions_nettoyé.csv")

# Extraction des dates uniques
dim_date = pd.DataFrame()
dim_date["Date"] = pd.to_datetime(df_trans["Date"]).drop_duplicates()

# Tri des dates
dim_date = dim_date.sort_values("Date").reset_index(drop=True)

# Création de la clé primaire
dim_date.insert(0, "Date_Key", range(1, len(dim_date) + 1))

# Extraction des informations temporelles
dim_date["Day"] = dim_date["Date"].dt.day
dim_date["Month"] = dim_date["Date"].dt.month
dim_date["Year"] = dim_date["Date"].dt.year
dim_date["Quarter"] = dim_date["Date"].dt.quarter

# Formatage de la date
dim_date["Date"] = dim_date["Date"].dt.strftime("%Y-%m-%d")

# Exportation
dim_date.to_csv("Data/Data_Warehouse/Dim_Date.csv", index=False)

print("Dim_Date créée avec succès !")
print(dim_date.head())

