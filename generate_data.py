# -*- coding: utf-8 -*-
"""
FINTRADE SOLUTIONS - Génération de jeux de données réalistes
Portfolio Data Analyst - Business Intelligence
"""

import os
import random
from datetime import datetime, timedelta
import pandas as pd
import numpy as np

# Seed pour reproductibilité
np.random.seed(42)
random.seed(42)

# Chemins
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# Constantes métier
VILLES = ["Dakar", "Thiès", "Saint-Louis", "Ziguinchor", "Kaolack", "Mbour", "Rufisque", "Diourbel", "Louga", "Tambacounda"]
SEGMENTS = ["Particulier", "PME", "Grande entreprise", "Revendeur"]
AGENCES = ["Agence Dakar Centre", "Agence Thiès", "Agence Saint-Louis", "Agence Ziguinchor", "Agence Kaolack", "Agence Mbour"]
CATEGORIES = ["Équipement", "Consommable", "Services", "Financement", "Microcrédit"]
PRODUITS = {
    "Équipement": ["Ordinateurs", "Mobilier bureau", "Équipement réseau", "Imprimantes"],
    "Consommable": ["Fournitures", "Cartouches", "Papier", "Emballages"],
    "Services": ["Formation", "Maintenance", "Conseil", "Assurance"],
    "Financement": ["Crédit PME", "Crédit équipement", "Ligne trésorerie"],
    "Microcrédit": ["Microcrédit personnel", "Microcrédit activité", "Crédit solidaire"]
}
MODES_PAIEMENT = ["Espèces", "Virement", "Carte bancaire", "Chèque", "Mobile money", "Crédit"]
STATUTS_PAIEMENT = ["Complété", "En attente", "Échoué", "Remboursé"]
STATUTS_CREDIT = ["En cours", "Remboursé", "En retard", "Défaut"]


def generate_clients(n=800):
    """Génère la table Clients."""
    prenoms_h = ["Mamadou", "Ibrahima", "Ousmane", "Abdoulaye", "Moussa", "Cheikh", "Modou", "Pape", "Souleymane", "Amadou"]
    prenoms_f = ["Aminata", "Fatou", "Mariama", "Awa", "Khadija", "Ramatoulaye", "Aissatou", "Ndeye", "Mame", "Adama"]
    noms = ["Diallo", "Sow", "Ba", "Fall", "Diop", "Ndiaye", "Kane", "Gueye", "Sy", "Mbaye", "Thiam", "Camara", "Sall", "Seck"]
    
    rows = []
    for i in range(1, n + 1):
        sexe = random.choice(["M", "F"])
        prenom = random.choice(prenoms_h if sexe == "M" else prenoms_f)
        nom = random.choice(noms)
        rows.append({
            "ID_Client": f"CL{i:05d}",
            "Nom": f"{prenom} {nom}",
            "Sexe": sexe,
            "Ville": random.choice(VILLES),
            "Segment": random.choices(SEGMENTS, weights=[50, 30, 10, 10], k=1)[0],
            "Score_credit": int(np.clip(np.random.normal(650, 80), 300, 850))
        })
    return pd.DataFrame(rows)


def generate_ventes(n=5000, clients_df=None):
    """Génère la table Ventes (liée aux clients)."""
    if clients_df is None:
        clients_df = generate_clients(100)
    client_ids = clients_df["ID_Client"].tolist()
    
    rows = []
    start = datetime(2023, 1, 1)
    end = datetime(2024, 12, 31)
    
    for _ in range(n):
        cat = random.choice(CATEGORIES)
        produit = random.choice(PRODUITS[cat])
        qte = max(1, int(np.random.exponential(3)))
        prix_u = round(np.random.lognormal(5, 1.5), 2)
        if cat in ["Financement", "Microcrédit"]:
            prix_u = round(prix_u * 10, 2)  # Montants plus élevés
        ca = round(qte * prix_u, 2)
        date = start + timedelta(days=random.randint(0, (end - start).days))
        rows.append({
            "Date": date.strftime("%Y-%m-%d"),
            "ID_Client": random.choice(client_ids),
            "Produit": produit,
            "Categorie": cat,
            "Quantite": qte,
            "Prix_unitaire": prix_u,
            "Chiffre_affaires": ca,
            "Agence": random.choice(AGENCES)
        })
    return pd.DataFrame(rows).sort_values("Date").reset_index(drop=True)


def generate_paiements(n=4000, ventes_df=None):
    """Génère la table Paiements."""
    rows = []
    start = datetime(2023, 1, 1)
    end = datetime(2024, 12, 31)
    
    for i in range(1, n + 1):
        montant = round(np.random.lognormal(6, 1.2), 2)
        mode = random.choices(MODES_PAIEMENT, weights=[15, 25, 20, 10, 25, 5], k=1)[0]
        statut = random.choices(STATUTS_PAIEMENT, weights=[85, 8, 4, 3], k=1)[0]
        date = start + timedelta(days=random.randint(0, (end - start).days))
        rows.append({
            "ID_Transaction": f"TXN{i:06d}",
            "Montant": montant,
            "Mode_paiement": mode,
            "Statut": statut,
            "Date": date.strftime("%Y-%m-%d")
        })
    return pd.DataFrame(rows).sort_values("Date").reset_index(drop=True)


def generate_credits(n=1200, clients_df=None):
    """Génère la table Crédits."""
    if clients_df is None:
        clients_df = generate_clients(200)
    client_ids = clients_df["ID_Client"].tolist()
    
    rows = []
    start = datetime(2023, 1, 1)
    end = datetime(2024, 6, 30)
    
    for _ in range(n):
        montant = round(random.choice([50000, 100000, 200000, 500000, 1000000, 2000000, 5000000]) * (0.8 + 0.4 * random.random()), 2)
        taux = round(8 + random.random() * 14, 2)
        duree_mois = random.choice([6, 12, 18, 24, 36])
        statut = random.choices(STATUTS_CREDIT, weights=[40, 45, 10, 5], k=1)[0]
        retard_jours = 0
        if statut == "En retard":
            retard_jours = random.randint(1, 90)
        elif statut == "Défaut":
            retard_jours = random.randint(90, 365)
        date_octroi = start + timedelta(days=random.randint(0, (end - start).days))
        rows.append({
            "ID_Client": random.choice(client_ids),
            "Montant_prete": montant,
            "Taux_interet": taux,
            "Duree_mois": duree_mois,
            "Statut_remboursement": statut,
            "Retard_jours": retard_jours,
            "Date_octroi": date_octroi.strftime("%Y-%m-%d")
        })
    return pd.DataFrame(rows)


def main():
    print("Génération des données FINTRADE SOLUTIONS...")
    clients = generate_clients(800)
    clients.to_csv(os.path.join(DATA_DIR, "clients.csv"), index=False, encoding="utf-8-sig")
    print(f"  clients.csv : {len(clients)} lignes")
    
    ventes = generate_ventes(5000, clients)
    ventes.to_csv(os.path.join(DATA_DIR, "ventes.csv"), index=False, encoding="utf-8-sig")
    print(f"  ventes.csv : {len(ventes)} lignes")
    
    paiements = generate_paiements(4000)
    paiements.to_csv(os.path.join(DATA_DIR, "paiements.csv"), index=False, encoding="utf-8-sig")
    print(f"  paiements.csv : {len(paiements)} lignes")
    
    credits = generate_credits(1200, clients)
    credits.to_csv(os.path.join(DATA_DIR, "credits.csv"), index=False, encoding="utf-8-sig")
    print(f"  credits.csv : {len(credits)} lignes")
    
    print("Terminé. Fichiers dans data/")


if __name__ == "__main__":
    main()
