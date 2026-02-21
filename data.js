// FINTRADE SOLUTIONS — Données dashboard
// Généré par scripts/kpi_analysis.py après generate_data.py + advanced_analysis.py
// Données de démo ci-dessous si les scripts n'ont pas été exécutés

(function () {
  var demo = {
    commerce: {
      ca_total: 28475000,
      marge_brute: 11390000,
      taux_marge_brute: 40,
      ca_par_produit: [
        { produit: "Crédit PME", ca: 6200000 },
        { produit: "Ordinateurs", ca: 4100000 },
        { produit: "Microcrédit activité", ca: 3800000 },
        { produit: "Formation", ca: 2900000 },
        { produit: "Ligne trésorerie", ca: 2500000 },
        { produit: "Mobilier bureau", ca: 2200000 },
        { produit: "Fournitures", ca: 1800000 },
        { produit: "Maintenance", ca: 1500000 },
        { produit: "Équipement réseau", ca: 1200000 },
        { produit: "Assurance", ca: 777000 }
      ],
      ca_par_agence: [
        { agence: "Agence Dakar Centre", ca: 9200000 },
        { agence: "Agence Thiès", ca: 5800000 },
        { agence: "Agence Saint-Louis", ca: 4200000 },
        { agence: "Agence Ziguinchor", ca: 3800000 },
        { agence: "Agence Kaolack", ca: 3200000 },
        { agence: "Agence Mbour", ca: 2375000 }
      ],
      ca_par_categorie: [
        { categorie: "Financement", ca: 9500000 },
        { categorie: "Équipement", ca: 7800000 },
        { categorie: "Services", ca: 5600000 },
        { categorie: "Microcrédit", ca: 3800000 },
        { categorie: "Consommable", ca: 1777000 }
      ],
      ca_mensuel: [
        { mois: "2023-01", ca: 1850000 },
        { mois: "2023-02", ca: 1920000 },
        { mois: "2023-03", ca: 2100000 },
        { mois: "2023-04", ca: 2050000 },
        { mois: "2023-05", ca: 2280000 },
        { mois: "2023-06", ca: 2400000 },
        { mois: "2023-07", ca: 2350000 },
        { mois: "2023-08", ca: 2500000 },
        { mois: "2023-09", ca: 2620000 },
        { mois: "2023-10", ca: 2580000 },
        { mois: "2023-11", ca: 2720000 },
        { mois: "2023-12", ca: 2820000 },
        { mois: "2024-01", ca: 2950000 },
        { mois: "2024-02", ca: 2880000 },
        { mois: "2024-03", ca: 3100000 }
      ],
      croissance_mensuelle: [
        { mois: "2023-01", taux_croissance: 0 },
        { mois: "2023-02", taux_croissance: 3.78 },
        { mois: "2023-03", taux_croissance: 9.38 },
        { mois: "2023-04", taux_croissance: -2.38 },
        { mois: "2023-05", taux_croissance: 11.22 },
        { mois: "2023-06", taux_croissance: 5.26 },
        { mois: "2023-07", taux_croissance: -2.08 },
        { mois: "2023-08", taux_croissance: 6.38 },
        { mois: "2023-09", taux_croissance: 4.8 },
        { mois: "2023-10", taux_croissance: -1.53 },
        { mois: "2023-11", taux_croissance: 5.43 },
        { mois: "2023-12", taux_croissance: 3.68 },
        { mois: "2024-01", taux_croissance: 4.61 },
        { mois: "2024-02", taux_croissance: -2.37 },
        { mois: "2024-03", taux_croissance: 7.64 }
      ],
      top10_clients: [
        { id_client: "CL00042", nom: "Aminata Sow", ca: 1250000 },
        { id_client: "CL00118", nom: "Mamadou Diallo", ca: 980000 },
        { id_client: "CL00255", nom: "Fatou Ba", ca: 875000 },
        { id_client: "CL00089", nom: "Ibrahima Ndiaye", ca: 760000 },
        { id_client: "CL00312", nom: "Mariama Gueye", ca: 690000 },
        { id_client: "CL00167", nom: "Ousmane Sy", ca: 620000 },
        { id_client: "CL00401", nom: "Awa Fall", ca: 580000 },
        { id_client: "CL00223", nom: "Abdoulaye Camara", ca: 540000 },
        { id_client: "CL00015", nom: "Khadija Sall", ca: 510000 },
        { id_client: "CL00388", nom: "Cheikh Thiam", ca: 487000 }
      ]
    },
    finance: {
      taux_defaut: 5.2,
      taux_remboursement: 44.8,
      revenus_interets: 12500000,
      par30_montant: 8500000,
      par30_pct: 12.5,
      encours_total: 68000000,
      delai_moyen_paiement_jours: 18,
      nb_credits_defaut: 62,
      nb_credits_rembourses: 538,
      nb_credits_retard: 95,
      nb_credits_actifs: 505
    },
    executif: {
      ca_total: 28475000,
      nb_transactions_paiement: 3420,
      montant_transactions: 18500000,
      nb_credits_actifs: 505,
      alertes: ["PAR 30 > 10% — Renforcer le suivi des encours en retard.", "Taux de défaut crédit > 5% — Revue des critères d'octroi recommandée."]
    },
    advanced: {
      rfm_counts: { "Standard": 420, "Champions": 95, "À risque": 78, "Nouveaux": 207 },
      forecast: [
        { mois: "P+1", prev_ca: 3020000 },
        { mois: "P+2", prev_ca: 2980000 },
        { mois: "P+3", prev_ca: 3120000 }
      ],
      correlation: [{ indicateur: "CA client vs Nb crédits", correlation: 0.42 }],
      clients_risque: [
        { ID_Client: "CL00102", Nom: "Modou Diop", montant_total: 2500000, retard_max: 120, nb_credits: 2 },
        { ID_Client: "CL00245", Nom: "Ndeye Mbaye", montant_total: 1800000, retard_max: 95, nb_credits: 1 },
        { ID_Client: "CL00067", Nom: "Pape Sall", montant_total: 1500000, retard_max: 88, nb_credits: 2 },
        { ID_Client: "CL00321", Nom: "Aissatou Thiam", montant_total: 1200000, retard_max: 75, nb_credits: 1 },
        { ID_Client: "CL00189", Nom: "Souleymane Camara", montant_total: 950000, retard_max: 62, nb_credits: 1 }
      ],
      rentabilite_produit: [
        { Produit: "Formation", CA: 2900000, Marge: 1305000, Taux_marge: 45 },
        { Produit: "Crédit PME", CA: 6200000, Marge: 2480000, Taux_marge: 40 },
        { Produit: "Maintenance", CA: 1500000, Marge: 585000, Taux_marge: 39 },
        { Produit: "Ordinateurs", CA: 4100000, Marge: 1435000, Taux_marge: 35 },
        { Produit: "Microcrédit activité", CA: 3800000, Marge: 1140000, Taux_marge: 30 },
        { Produit: "Ligne trésorerie", CA: 2500000, Marge: 750000, Taux_marge: 30 },
        { Produit: "Mobilier bureau", CA: 2200000, Marge: 616000, Taux_marge: 28 },
        { Produit: "Fournitures", CA: 1800000, Marge: 450000, Taux_marge: 25 },
        { Produit: "Équipement réseau", CA: 1200000, Marge: 300000, Taux_marge: 25 },
        { Produit: "Assurance", CA: 777000, Marge: 155400, Taux_marge: 20 }
      ]
    },
    generated_at: new Date().toISOString()
  };

  window.FINTRADE_DATA = typeof window.FINTRADE_DATA !== 'undefined' ? window.FINTRADE_DATA : demo;
})();
