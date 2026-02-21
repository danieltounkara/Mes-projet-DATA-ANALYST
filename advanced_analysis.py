# -*- coding: utf-8 -*-
"""
FINTRADE SOLUTIONS - Analyses avancées
Segmentation RFM, forecasting, corrélation, clients à risque, rentabilité produit
"""

import os
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_data():
    clients = pd.read_csv(os.path.join(DATA_DIR, "clients.csv"), encoding="utf-8-sig")
    ventes = pd.read_csv(os.path.join(DATA_DIR, "ventes.csv"), encoding="utf-8-sig")
    credits = pd.read_csv(os.path.join(DATA_DIR, "credits.csv"), encoding="utf-8-sig")
    ventes["Date"] = pd.to_datetime(ventes["Date"])
    credits["Date_octroi"] = pd.to_datetime(credits["Date_octroi"])
    return clients, ventes, credits


def rfm_analysis(ventes, clients):
    """Segmentation RFM (Récence, Fréquence, Montant)."""
    ref = ventes["Date"].max()
    last_per_client = ventes.groupby("ID_Client")["Date"].max()
    agg = ventes.groupby("ID_Client").agg(
        Frequence=("Date", "count"),
        Montant=("Chiffre_affaires", "sum"),
    ).reset_index()
    agg["Recence"] = (ref - agg["ID_Client"].map(last_per_client)).dt.days
    agg["R"] = pd.qcut(agg["Recence"].rank(method="first"), 5, labels=[5, 4, 3, 2, 1])
    agg["F"] = pd.qcut(agg["Frequence"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5])
    agg["M"] = pd.qcut(agg["Montant"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5])
    agg["RFM_Score"] = agg["R"].astype(str) + agg["F"].astype(str) + agg["M"].astype(str)
    agg["Segment_RFM"] = "Standard"
    agg.loc[agg["R"].astype(int) >= 4 & (agg["F"].astype(int) >= 4 | agg["M"].astype(int) >= 4), "Segment_RFM"] = "Champions"
    agg.loc[agg["R"].astype(int) <= 2 & (agg["F"].astype(int) >= 3), "Segment_RFM"] = "À risque"
    agg.loc[agg["R"].astype(int) >= 4 & agg["F"].astype(int) <= 2, "Segment_RFM"] = "Nouveaux"
    return agg


def forecasting_simple(ventes):
    """Prévision ventes simple (moyenne mobile + tendance)."""
    ca_mensuel = ventes.set_index("Date").resample("ME")["Chiffre_affaires"].sum()
    if len(ca_mensuel) < 3:
        return []
    last = ca_mensuel.iloc[-3:].mean()
    trend = (ca_mensuel.iloc[-1] - ca_mensuel.iloc[-3]) / 3 if len(ca_mensuel) >= 3 else 0
    prochains = []
    for i in range(1, 4):
        prev = last + trend * i
        prochains.append({"mois": f"P+{i}", "prev_ca": round(prev, 2)})
    return prochains


def correlation_analysis(ventes, credits):
    """Corrélations (ex. score crédit vs montant achat, etc.)."""
    # Merge ventes-clients-credits si possible; sinon indicateurs agrégés
    corr_list = []
    # Exemple : par client, CA vs nombre de crédits
    ca_client = ventes.groupby("ID_Client")["Chiffre_affaires"].sum()
    nb_credits = credits.groupby("ID_Client").size()
    join = ca_client.reindex(nb_credits.index).fillna(0)
    if len(join) > 2 and nb_credits.cov(join) != 0:
        corr = np.corrcoef(nb_credits, join)[0, 1]
        corr_list.append({"indicateur": "CA client vs Nb crédits", "correlation": round(float(corr), 4)})
    return corr_list if corr_list else [{"indicateur": "N/A", "correlation": 0}]


def clients_risque(credits, clients):
    """Détection clients à risque (défaut ou retard important)."""
    risque = credits[credits["Statut_remboursement"].isin(["Défaut", "En retard"])].groupby("ID_Client").agg(
        montant_total=("Montant_prete", "sum"),
        retard_max=("Retard_jours", "max"),
        nb_credits=("ID_Client", "count"),
    ).reset_index()
    risque = risque.merge(clients[["ID_Client", "Nom", "Score_credit", "Segment"]], on="ID_Client", how="left")
    risque = risque.sort_values("retard_max", ascending=False).head(20)
    return risque.to_dict(orient="records")


def rentabilité_produit(ventes):
    """Rentabilité par produit (marge simulée)."""
    ventes = ventes.copy()
    ventes["Cout_estime"] = ventes["Chiffre_affaires"] * (0.5 + 0.2 * np.random.random(len(ventes)))
    ventes["Marge"] = ventes["Chiffre_affaires"] - ventes["Cout_estime"]
    renta = ventes.groupby("Produit").agg(CA=("Chiffre_affaires", "sum"), Marge=("Marge", "sum")).reset_index()
    renta["Taux_marge"] = (renta["Marge"] / renta["CA"] * 100).round(2)
    renta = renta.sort_values("Marge", ascending=False)
    return renta.to_dict(orient="records")


def main():
    clients, ventes, credits = load_data()
    print("=== Analyses avancées FINTRADE SOLUTIONS ===\n")
    rfm = rfm_analysis(ventes, clients)
    print("Segments RFM:", rfm["Segment_RFM"].value_counts().to_string())
    forecast = forecasting_simple(ventes)
    print("Prévisions CA:", forecast)
    corr = correlation_analysis(ventes, credits)
    print("Corrélations:", corr)
    risque = clients_risque(credits, clients)
    print("Nombre clients à risque (top 20):", len(risque))
    renta = rentabilité_produit(ventes)
    print("Rentabilité par produit (top 5):", renta[:5])
    # Export JSON pour dashboard
    import json
    export = {
        "rfm_counts": rfm["Segment_RFM"].value_counts().to_dict(),
        "forecast": forecast,
        "correlation": corr,
        "clients_risque": risque,
        "rentabilite_produit": renta,
    }
    with open(os.path.join(OUTPUT_DIR, "advanced_analysis.json"), "w", encoding="utf-8") as f:
        json.dump(export, f, ensure_ascii=False, indent=2)
    rfm.to_csv(os.path.join(OUTPUT_DIR, "rfm_segments.csv"), index=False, encoding="utf-8-sig")
    print("\nExports dans output/")


if __name__ == "__main__":
    main()
