# -*- coding: utf-8 -*-
"""
FINTRADE SOLUTIONS - EDA et Nettoyage des données
"""

import os
import pandas as pd
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_data():
    """Charge les 4 jeux de données."""
    clients = pd.read_csv(os.path.join(DATA_DIR, "clients.csv"), encoding="utf-8-sig")
    ventes = pd.read_csv(os.path.join(DATA_DIR, "ventes.csv"), encoding="utf-8-sig")
    paiements = pd.read_csv(os.path.join(DATA_DIR, "paiements.csv"), encoding="utf-8-sig")
    credits = pd.read_csv(os.path.join(DATA_DIR, "credits.csv"), encoding="utf-8-sig")
    return clients, ventes, paiements, credits


def clean_clients(df):
    """Nettoyage table Clients."""
    df = df.dropna(subset=["ID_Client", "Nom", "Score_credit"])
    df["Score_credit"] = pd.to_numeric(df["Score_credit"], errors="coerce")
    df["Score_credit"] = df["Score_credit"].clip(300, 850)
    df["Segment"] = df["Segment"].fillna("Particulier")
    return df


def clean_ventes(df):
    """Nettoyage table Ventes."""
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date", "Chiffre_affaires"])
    df["Quantite"] = pd.to_numeric(df["Quantite"], errors="coerce").fillna(1).astype(int)
    df["Prix_unitaire"] = pd.to_numeric(df["Prix_unitaire"], errors="coerce")
    df["Chiffre_affaires"] = pd.to_numeric(df["Chiffre_affaires"], errors="coerce")
    df = df[df["Chiffre_affaires"] > 0]
    return df


def clean_paiements(df):
    """Nettoyage table Paiements."""
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Montant"] = pd.to_numeric(df["Montant"], errors="coerce")
    df = df.dropna(subset=["Date", "Montant"])
    df = df[df["Montant"] > 0]
    return df


def clean_credits(df):
    """Nettoyage table Crédits."""
    df["Date_octroi"] = pd.to_datetime(df["Date_octroi"], errors="coerce")
    for col in ["Montant_prete", "Taux_interet", "Duree_mois", "Retard_jours"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["Montant_prete", "Taux_interet"])
    df["Retard_jours"] = df["Retard_jours"].fillna(0).astype(int)
    return df


def run_eda(clients, ventes, paiements, credits):
    """Résumé EDA."""
    print("=== EDA FINTRADE SOLUTIONS ===\n")
    print("CLIENTS:", clients.shape, "\n", clients.describe(include="all").to_string(), "\n")
    print("VENTES:", ventes.shape, "\n", ventes.describe(include="all").to_string(), "\n")
    print("PAIEMENTS:", paiements.shape, "\n", paiements.describe(include="all").to_string(), "\n")
    print("CRÉDITS:", credits.shape, "\n", credits.describe(include="all").to_string())
    print("\nValeurs manquantes:\n", pd.concat([clients.isnull().sum(), ventes.isnull().sum(), paiements.isnull().sum(), credits.isnull().sum()], axis=1))


def main():
    clients, ventes, paiements, credits = load_data()
    print("Données chargées.")
    clients = clean_clients(clients)
    ventes = clean_ventes(ventes)
    paiements = clean_paiements(paiements)
    credits = clean_credits(credits)
    print("Nettoyage effectué.")
    run_eda(clients, ventes, paiements, credits)
    # Sauvegarde nettoyées
    clients.to_csv(os.path.join(DATA_DIR, "clients.csv"), index=False, encoding="utf-8-sig")
    ventes.to_csv(os.path.join(DATA_DIR, "ventes.csv"), index=False, encoding="utf-8-sig")
    paiements.to_csv(os.path.join(DATA_DIR, "paiements.csv"), index=False, encoding="utf-8-sig")
    credits.to_csv(os.path.join(DATA_DIR, "credits.csv"), index=False, encoding="utf-8-sig")
    print("Fichiers mis à jour dans data/")


if __name__ == "__main__":
    main()
