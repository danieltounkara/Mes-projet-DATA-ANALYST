# FINTRADE SOLUTIONS — Projet Portfolio Data Analyst

## Contexte entreprise

**FINTRADE SOLUTIONS** opère dans :
- Commerce de gros et détail
- Distribution de produits financiers (microcrédit, financement PME)
- Gestion des paiements clients
- Analyse des performances commerciales

Avec : plusieurs agences, base clients importante, ventes quotidiennes, transactions financières, données de crédit et de stock.

---

## Objectifs du projet

- **EDA** : Analyse exploratoire des données
- **Nettoyage & préparation** : Pipelines de données
- **KPI** : Modélisation des indicateurs clés (commerce & finance)
- **Dashboards** : Commercial, Financier, Exécutif
- **Analyses avancées** : Segmentation (RFM), forecasting, corrélation, clients à risque, rentabilité produit
- **Recommandations** : Stratégiques basées sur les données

---

## Structure du projet

```
PROJET DATA ANALYST/
├── README.md
├── requirements.txt
├── data/                    # Données simulées (CSV)
│   ├── clients.csv
│   ├── ventes.csv
│   ├── paiements.csv
│   └── credits.csv
├── scripts/
│   ├── generate_data.py     # Génération des jeux de données
│   ├── eda_cleaning.py      # EDA et nettoyage
│   ├── kpi_analysis.py      # Calcul des KPI
│   └── advanced_analysis.py # RFM, forecasting, corrélation, risque
├── output/                  # Exports pour le dashboard (JSON)
│   └── kpi_export.json
└── dashboard/               # Application web
    ├── index.html
    ├── css/
    │   └── style.css
    └── js/
        ├── app.js
        └── charts.js
```

---

## Installation

1. **Créer l’environnement et installer les dépendances :**
   ```bash
   python -m venv venv
   venv\Scripts\activate   # Windows
   pip install -r requirements.txt
   ```

2. **Générer les données et exporter les KPI pour le dashboard :**
   ```bash
   python scripts/generate_data.py
   python scripts/eda_cleaning.py
   python scripts/advanced_analysis.py
   python scripts/kpi_analysis.py
   ```
   L’ordre est important : `advanced_analysis.py` doit être exécuté avant `kpi_analysis.py` pour que le fichier `dashboard/js/data.js` contienne aussi les analyses avancées (RFM, prévisions, clients à risque, rentabilité).

---

## Lancer le dashboard

- **Sans Python** : ouvrir directement `dashboard/index.html` dans un navigateur. Des **données de démo** sont incluses pour visualiser les graphiques.
- **Avec données réelles** : après avoir exécuté les scripts ci-dessus, régénérer `data.js` puis ouvrir à nouveau `dashboard/index.html`, ou servir le dossier :
  ```bash
  cd dashboard
  python -m http.server 8080
  # Puis ouvrir http://localhost:8080
  ```

---

## KPI suivis

| Commerce | Finance |
|----------|---------|
| CA total | Taux de défaut |
| CA par produit / agence | Taux de remboursement |
| Marge brute | Revenus d'intérêts |
| Croissance mensuelle | PAR 30 |
| Top 10 clients | Délai moyen de paiement |

---

## Technologies

- **Données** : Python, pandas, numpy
- **Analyse** : scikit-learn (clustering, RFM), statsmodels (forecasting)
- **Dashboard** : HTML5, CSS3, JavaScript, Chart.js
