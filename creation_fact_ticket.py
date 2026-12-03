
import pandas as pd

# Lecture des tables
df_trans = pd.read_csv("Data/Transactions_nettoyé.csv")

dim_date = pd.read_csv("Data/Data_Warehouse/Dim_Date.csv")
dim_outlet = pd.read_csv("Data/Data_Warehouse/Dim_Outlet.csv")
dim_payment = pd.read_csv("Data/Data_Warehouse/Dim_Payment.csv")
dim_loyalty = pd.read_csv("Data/Data_Warehouse/Dim_Loyalty.csv")

# Préparation de la date
df_trans["Date"] = pd.to_datetime(df_trans["Date"])
dim_date["Date"] = pd.to_datetime(dim_date["Date"])

# Ajout de Date_Key
fact_ticket = df_trans.merge(
    dim_date[["Date", "Date_Key"]],
    on="Date",
    how="left",
    validate="many_to_one"
)

# Ajout de Outlet_Key
fact_ticket = fact_ticket.merge(
    dim_outlet,
    on="Outlet",
    how="left",
    validate="many_to_one"
)

# Ajout de Payment_Key
fact_ticket = fact_ticket.merge(
    dim_payment,
    on="PaymentMethod",
    how="left",
    validate="many_to_one"
)

# Ajout de Loyalty_Key
fact_ticket = fact_ticket.merge(
    dim_loyalty,
    on="UseLoyaltyCard",
    how="left",
    validate="many_to_one"
)

# Sélection des colonnes nécessaires
fact_ticket = fact_ticket[
    [
        "ReceiptNumber",
        "Date_Key",
        "Outlet_Key",
        "Payment_Key",
        "Loyalty_Key",
        "Time",
        "NetSales",
        "Tax",
        "TotalAmount",
        "TotalItem"
    ]
]

# Exportation de la table de faits
fact_ticket.to_csv(
    "Data/Data_Warehouse/Fact_Ticket.csv",
    index=False
)

# Vérification du résultat
print("Fact_Ticket créée avec succès !")
print(fact_ticket.head())
print("Nombre de lignes :", len(fact_ticket))
print("Valeurs manquantes :")
print(fact_ticket.isnull().sum())

