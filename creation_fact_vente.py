
import pandas as pd

# Lecture des tables
ticket_produit = pd.read_csv("Data/Ticket_Produit.csv")

dim_product = pd.read_csv("Data/Data_Warehouse/Dim_Product.csv")
fact_ticket = pd.read_csv("Data/Data_Warehouse/Fact_Ticket.csv")

# Fusion entre Ticket_Produit et Dim_Product
fact_vente = ticket_produit.merge(
    dim_product[["ProductId", "Product_Key", "Price"]],
    on="ProductId",
    how="left",
    validate="many_to_one"
)

# Récupération des clés du ticket
fact_vente = fact_vente.merge(
    fact_ticket[
        [
            "ReceiptNumber",
            "Date_Key",
            "Outlet_Key",
            "Payment_Key",
            "Loyalty_Key"
        ]
    ],
    on="ReceiptNumber",
    how="left",
    validate="many_to_one"
)

# Renommer le prix
fact_vente = fact_vente.rename(
    columns={"Price": "UnitPrice"}
)

# Création de la quantité
fact_vente["Quantity"] = 1

# Calcul du montant de chaque ligne
fact_vente["LineAmount"] = (
    fact_vente["UnitPrice"] * fact_vente["Quantity"]
)

# Sélection des colonnes finales
fact_vente = fact_vente[
    [
        "ReceiptNumber",
        "Product_Key",
        "Date_Key",
        "Outlet_Key",
        "Payment_Key",
        "Loyalty_Key",
        "UnitPrice",
        "Quantity",
        "LineAmount"
    ]
]

# Exportation
fact_vente.to_csv(
    "Data/Data_Warehouse/Fact_Vente.csv",
    index=False
)

# Vérification
print("Fact_Vente créée avec succès !")
print(fact_vente.head())
print("Nombre de lignes :", len(fact_vente))
print("Valeurs manquantes :")
print(fact_vente.isnull().sum())

