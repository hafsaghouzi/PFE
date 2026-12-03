
import pandas as pd

# Lecture des transactions
df_trans = pd.read_csv("Data/Transactions_nettoyé.csv")

# Extraction des méthodes de paiement
dim_payment = pd.DataFrame()
dim_payment["PaymentMethod"] = sorted(
    df_trans["PaymentMethod"].dropna().unique()
)

# Création de la clé primaire
dim_payment.insert(0, "Payment_Key", range(1, len(dim_payment) + 1))

# Exportation
dim_payment.to_csv("Data/Data_Warehouse/Dim_Payment.csv", index=False)

print("Dim_Payment créée avec succès !")
print(dim_payment)

