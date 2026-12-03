
import pandas as pd
import os

# Chemin du Data Warehouse
path = "Data/Data_Warehouse"

# Lecture des tables
dim_product = pd.read_csv(f"{path}/Dim_Product.csv")
dim_date = pd.read_csv(f"{path}/Dim_Date.csv")
dim_outlet = pd.read_csv(f"{path}/Dim_Outlet.csv")
dim_payment = pd.read_csv(f"{path}/Dim_Payment.csv")
dim_loyalty = pd.read_csv(f"{path}/Dim_Loyalty.csv")

fact_ticket = pd.read_csv(f"{path}/Fact_Ticket.csv")
fact_vente = pd.read_csv(f"{path}/Fact_Vente.csv")

# Affichage du nombre de lignes
print("===== NOMBRE DE LIGNES =====")

tables = {
    "Dim_Product": dim_product,
    "Dim_Date": dim_date,
    "Dim_Outlet": dim_outlet,
    "Dim_Payment": dim_payment,
    "Dim_Loyalty": dim_loyalty,
    "Fact_Ticket": fact_ticket,
    "Fact_Vente": fact_vente
}

for name, df in tables.items():
    print(name, ":", len(df), "lignes")

# Vérification des clés étrangères
print("\n===== VERIFICATION DES CLES =====")

checks = {
    "Product_Key": (fact_vente, dim_product, "Product_Key"),
    "Date_Key": (fact_vente, dim_date, "Date_Key"),
    "Outlet_Key": (fact_vente, dim_outlet, "Outlet_Key"),
    "Payment_Key": (fact_vente, dim_payment, "Payment_Key"),
    "Loyalty_Key": (fact_vente, dim_loyalty, "Loyalty_Key")
}

checks_ticket = {
    "Date_Key": (fact_ticket, dim_date, "Date_Key"),
    "Outlet_Key": (fact_ticket, dim_outlet, "Outlet_Key"),
    "Payment_Key": (fact_ticket, dim_payment, "Payment_Key"),
    "Loyalty_Key": (fact_ticket, dim_loyalty, "Loyalty_Key")
}

for name, (fact, dimension, key) in {**checks, **checks_ticket}.items():
    missing = fact[key].isnull().sum()
    print(name, ":", missing, "valeurs manquantes")

# Vérification des doublons
print("\n===== VERIFICATION DES DOUBLONS =====")

print(
    "Doublons Fact_Ticket :",
    fact_ticket["ReceiptNumber"].duplicated().sum()
)

print(
    "Doublons Fact_Vente :",
    fact_vente[["ReceiptNumber", "Product_Key"]].duplicated().sum()
)

# Vérification du nombre de tickets
print("\n===== VERIFICATION DES TICKETS =====")

print(
    "Tickets uniques :",
    fact_ticket["ReceiptNumber"].nunique()
)

print(
    "Tickets dans Fact_Vente :",
    fact_vente["ReceiptNumber"].nunique()
)

print("\nVerification terminee !")

