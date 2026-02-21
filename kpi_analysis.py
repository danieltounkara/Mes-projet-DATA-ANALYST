# -*- coding: utf-8 -*-
"""
FINTRADE SOLUTIONS - Calcul des KPI et export pour dashboard
"""

import os
import json
import pandas as pd
import numpy as np
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
DASHBOARD_JS = os.path.join(BASE_DIR, "dashboard", "js", "data.js")
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(os.path.dirname(DASHBOARD_JS), exist_ok=True)


def load_data():
    clients = pd.read_csv(os.path.join(DATA_DIR, "clients.csv"), encoding="utf-8-sig")
    ventes = pd.read_csv(os.path.join(DATA_DIR, "ventes.csv"), encoding="utf-8-sig")
    paiements = pd.read_csv(os.path.join(DATA_DIR, "paiements.csv"), encoding="utf-8-sig")
    credits = pd.read_csv(os.path.join(DATA_DIR, "credits.csv"), encoding="utf-8-sig")
    ventes["Date"] = pd.to_datetime(ventes["Date"])
    paiements["Date"] = pd.to_datetime(paiements["Date"])
    credits["Date_octroi"] = pd.to_datetime(credits["Date_octroi"])
    return clients, ventes, paiements, credits


def _nb_credits_actifs(credits):
    return len(credits[credits["Statut_remboursement"].isin(["En cours", "En retard"])])


def kpi_commerce(ventes, clients):
    """KPI Commerce."""
    ca_total = ventes["Chiffre_affaires"].sum()
    ca_par_produit = ventes.groupby("Produit")["Chiffre_affaires"].sum().sort_values(ascending=False)
    ca_par_agence = ventes.groupby("Agence")["Chiffre_affaires"].sum().sort_values(ascending=False)
    ca_par_categorie = ventes.groupby("Categorie")["Chiffre_affaires"].sum().sort_values(ascending=False)
    # Marge brute simulée (coût ~60% du CA)
    ventes["Cout_estime"] = ventes["Chiffre_affaires"] * 0.6
    marge_brute = (ventes["Chiffre_affaires"] - ventes["Cout_estime"]).sum()
    taux_marge = (marge_brute / ca_total * 100) if ca_total else 0
    # CA mensuel pour croissance
    ca_mensuel = ventes.set_index("Date").resample("ME")["Chiffre_affaires"].sum()
    ca_mensuel_list = [{"mois": str(k)[:7], "ca": round(v, 2)} for k, v in ca_mensuel.items()]
    croissance = []
    prev = None
    for m in ca_mensuel_list:
        v = m["ca"]
        crois = ((v - prev) / prev * 100) if prev and prev else 0
        croissance.append({"mois": m["mois"], "taux_croissance": round(crois, 2)})
        prev = v
    # Top 10 clients
    top_clients = ventes.groupby("ID_Client")["Chiffre_affaires"].sum().nlargest(10)
    top_clients_noms = clients.set_index("ID_Client")["Nom"].to_dict()
    top10 = [{"id_client": k, "nom": top_clients_noms.get(k, k), "ca": round(v, 2)} for k, v in top_clients.items()]
    return {
        "ca_total": round(ca_total, 2),
        "marge_brute": round(marge_brute, 2),
        "taux_marge_brute": round(taux_marge, 2),
        "ca_par_produit": [{"produit": k, "ca": round(v, 2)} for k, v in ca_par_produit.items()],
        "ca_par_agence": [{"agence": k, "ca": round(v, 2)} for k, v in ca_par_agence.items()],
        "ca_par_categorie": [{"categorie": k, "ca": round(v, 2)} for k, v in ca_par_categorie.items()],
        "ca_mensuel": ca_mensuel_list,
        "croissance_mensuelle": croissance,
        "top10_clients": top10,
    }


def kpi_finance(credits, paiements):
    """KPI Finance."""
    n_credits = len(credits)
    defaut = credits[credits["Statut_remboursement"] == "Défaut"]
    rembourse = credits[credits["Statut_remboursement"] == "Remboursé"]
    en_retard = credits[credits["Statut_remboursement"] == "En retard"]
    nb_credits_actifs = _nb_credits_actifs(credits)
    taux_defaut = len(defaut) / n_credits * 100 if n_credits else 0
    taux_remboursement = len(rembourse) / n_credits * 100 if n_credits else 0
    # Revenus d'intérêts simulés (simplifié)
    credits["Interets_estimes"] = credits["Montant_prete"] * (credits["Taux_interet"] / 100) * (credits["Duree_mois"] / 12)
    revenus_interets = credits["Interets_estimes"].sum()
    # PAR 30 : encours avec retard > 30 jours
    par30 = credits[credits["Retard_jours"] > 30]["Montant_prete"].sum()
    encours_total = credits[credits["Statut_remboursement"].isin(["En cours", "En retard", "Défaut"])]["Montant_prete"].sum()
    par30_pct = (par30 / encours_total * 100) if encours_total else 0
    # Délai moyen paiement : sur table paiements (écart date facture -> date paiement simulé via statut)
    paiements_ok = paiements[paiements["Statut"] == "Complété"]
    delai_moyen_jours = 15  # simulé
    return {
        "taux_defaut": round(taux_defaut, 2),
        "taux_remboursement": round(taux_remboursement, 2),
        "revenus_interets": round(revenus_interets, 2),
        "par30_montant": round(par30, 2),
        "par30_pct": round(par30_pct, 2),
        "encours_total": round(encours_total, 2),
        "delai_moyen_paiement_jours": delai_moyen_jours,
        "nb_credits_defaut": int(len(defaut)),
        "nb_credits_rembourses": int(len(rembourse)),
        "nb_credits_retard": int(len(en_retard)),
        "nb_credits_actifs": int(nb_credits_actifs),
    }


def kpi_executif(ventes, credits, paiements):
    """Vue synthétique exécutive."""
    ca = ventes["Chiffre_affaires"].sum()
    nb_transactions = len(paiements[paiements["Statut"] == "Complété"])
    mt_transactions = paiements[paiements["Statut"] == "Complété"]["Montant"].sum()
    nb_credits_actifs = len(credits[credits["Statut_remboursement"].isin(["En cours", "En retard"])])
    encours_total = credits[credits["Statut_remboursement"].isin(["En cours", "En retard"])]["Montant_prete"].sum()
    par30_mt = credits[credits["Retard_jours"] > 30]["Montant_prete"].sum()
    alertes = []
    if credits["Statut_remboursement"].eq("Défaut").sum() > len(credits) * 0.05:
        alertes.append("Taux de défaut crédit > 5%")
    if encours_total > 0 and par30_mt > encours_total * 0.1:
        alertes.append("PAR 30 élevé")
    return {
        "ca_total": round(ca, 2),
        "nb_transactions_paiement": int(nb_transactions),
        "montant_transactions": round(mt_transactions, 2),
        "nb_credits_actifs": int(nb_credits_actifs),
        "alertes": alertes if alertes else ["Aucune alerte majeure"],
    }


def build_dashboard_payload(clients, ventes, paiements, credits):
    """Construit l'objet JSON complet pour le dashboard."""
    kpi_c = kpi_commerce(ventes, clients)
    kpi_f = kpi_finance(credits, paiements)
    kpi_e = kpi_executif(ventes, credits, paiements)
    payload = {
        "commerce": kpi_c,
        "finance": kpi_f,
        "executif": kpi_e,
        "generated_at": datetime.now().isoformat(),
    }
    advanced_path = os.path.join(OUTPUT_DIR, "advanced_analysis.json")
    if os.path.exists(advanced_path):
        try:
            with open(advanced_path, "r", encoding="utf-8") as f:
                payload["advanced"] = json.load(f)
        except Exception:
            pass
    return payload


def main():
    clients, ventes, paiements, credits = load_data()
    payload = build_dashboard_payload(clients, ventes, paiements, credits)
    with open(os.path.join(OUTPUT_DIR, "kpi_export.json"), "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    # Export pour dashboard : fichier JS pour chargement sans serveur
    js_content = "// Données générées par kpi_analysis.py - FINTRADE SOLUTIONS\nwindow.FINTRADE_DATA = " + json.dumps(payload, ensure_ascii=False) + ";\n"
    with open(DASHBOARD_JS, "w", encoding="utf-8") as f:
        f.write(js_content)
    print("KPI exportés vers output/kpi_export.json et dashboard/js/data.js")
    print("Commerce - CA total:", payload["commerce"]["ca_total"])
    print("Finance - Taux défaut:", payload["finance"]["taux_defaut"], "%")


if __name__ == "__main__":
    main()
