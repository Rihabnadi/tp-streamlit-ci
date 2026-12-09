import pandas as pd


def charger_donnees():
    data = {
        "Mois": ["Janvier", "Février", "Mars", "Avril"],
        "Ventes": [150, 200, 180, 250],
        "Objectif": [160, 180, 200, 220],
    }
    return pd.DataFrame(data)


def calculer_total_ventes(df):
    return int(df["Ventes"].sum())
