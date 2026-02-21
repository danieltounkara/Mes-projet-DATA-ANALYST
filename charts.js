/**
 * FINTRADE SOLUTIONS — Graphiques Chart.js
 * Utilise window.FINTRADE_DATA
 */

(function () {
  const D = window.FINTRADE_DATA || {};
  const colors = [
    '#3b82f6', '#22c55e', '#f59e0b', '#ef4444', '#8b5cf6',
    '#06b6d4', '#ec4899', '#84cc16', '#f97316', '#6366f1'
  ];
  const gridColor = 'rgba(139, 156, 179, 0.15)';
  const textColor = '#e6edf3';

  const defaultOptions = {
    responsive: true,
    maintainAspectRatio: true,
    plugins: {
      legend: {
        labels: { color: textColor, font: { size: 11 } }
      }
    },
    scales: {
      x: {
        grid: { color: gridColor },
        ticks: { color: textColor, maxRotation: 45 }
      },
      y: {
        grid: { color: gridColor },
        ticks: { color: textColor }
      }
    }
  };

  let chartInstances = {};

  function destroy(id) {
    if (chartInstances[id]) {
      chartInstances[id].destroy();
      chartInstances[id] = null;
    }
  }

  function chartExecCa() {
    const c = D.commerce || {};
    const labels = (c.ca_mensuel || []).map(x => x.mois);
    const data = (c.ca_mensuel || []).map(x => x.ca);
    destroy('chart-exec-ca');
    const ctx = document.getElementById('chart-exec-ca');
    if (!ctx) return;
    chartInstances['chart-exec-ca'] = new Chart(ctx, {
      type: 'line',
      data: {
        labels,
        datasets: [{ label: 'CA (FCFA)', data, borderColor: colors[0], backgroundColor: colors[0] + '20', fill: true, tension: 0.3 }]
      },
      options: { ...defaultOptions }
    });
  }

  function chartExecFinance() {
    const f = D.finance || {};
    const e = D.executif || {};
    const actifs = e.nb_credits_actifs || 0;
    const retard = f.nb_credits_retard || 0;
    const enCours = Math.max(0, actifs - retard);
    destroy('chart-exec-finance');
    const ctx = document.getElementById('chart-exec-finance');
    if (!ctx) return;
    chartInstances['chart-exec-finance'] = new Chart(ctx, {
      type: 'doughnut',
      data: {
        labels: ['Remboursés', 'En cours', 'En retard', 'Défaut'],
        datasets: [{
          data: [f.nb_credits_rembourses || 0, enCours, retard, f.nb_credits_defaut || 0],
          backgroundColor: [colors[1], colors[0], colors[2], colors[3]]
        }]
      },
      options: { ...defaultOptions, plugins: { legend: { position: 'right' } } }
    });
  }

  function chartCaEvolution() {
    const c = D.commerce || {};
    const labels = (c.ca_mensuel || []).map(x => x.mois);
    const data = (c.ca_mensuel || []).map(x => x.ca);
    destroy('chart-ca-evolution');
    const ctx = document.getElementById('chart-ca-evolution');
    if (!ctx) return;
    chartInstances['chart-ca-evolution'] = new Chart(ctx, {
      type: 'line',
      data: {
        labels,
        datasets: [{ label: 'CA mensuel', data, borderColor: colors[0], backgroundColor: colors[0] + '30', fill: true, tension: 0.3 }]
      },
      options: { ...defaultOptions }
    });
  }

  function chartCaAgence() {
    const list = (D.commerce && D.commerce.ca_par_agence) || [];
    destroy('chart-ca-agence');
    const ctx = document.getElementById('chart-ca-agence');
    if (!ctx) return;
    chartInstances['chart-ca-agence'] = new Chart(ctx, {
      type: 'bar',
      data: {
        labels: list.map(x => x.agence),
        datasets: [{ label: 'CA', data: list.map(x => x.ca), backgroundColor: colors.slice(0, list.length) }]
      },
      options: { ...defaultOptions, indexAxis: 'y' }
    });
  }

  function chartCaCategorie() {
    const list = (D.commerce && D.commerce.ca_par_categorie) || [];
    destroy('chart-ca-categorie');
    const ctx = document.getElementById('chart-ca-categorie');
    if (!ctx) return;
    chartInstances['chart-ca-categorie'] = new Chart(ctx, {
      type: 'pie',
      data: {
        labels: list.map(x => x.categorie),
        datasets: [{ data: list.map(x => x.ca), backgroundColor: colors }]
      },
      options: { ...defaultOptions }
    });
  }

  function chartCaProduit() {
    const list = (D.commerce && D.commerce.ca_par_produit) || [];
    destroy('chart-ca-produit');
    const ctx = document.getElementById('chart-ca-produit');
    if (!ctx) return;
    chartInstances['chart-ca-produit'] = new Chart(ctx, {
      type: 'bar',
      data: {
        labels: list.map(x => x.produit),
        datasets: [{ label: 'CA', data: list.map(x => x.ca), backgroundColor: colors[0] }]
      },
      options: { ...defaultOptions }
    });
  }

  function chartTopClients() {
    const list = (D.commerce && D.commerce.top10_clients) || [];
    destroy('chart-top-clients');
    const ctx = document.getElementById('chart-top-clients');
    if (!ctx) return;
    chartInstances['chart-top-clients'] = new Chart(ctx, {
      type: 'bar',
      data: {
        labels: list.map(x => (x.nom || x.id_client).substring(0, 15)),
        datasets: [{ label: 'CA', data: list.map(x => x.ca), backgroundColor: colors[2] }]
      },
      options: { ...defaultOptions, indexAxis: 'y' }
    });
  }

  function chartCroissance() {
    const list = (D.commerce && D.commerce.croissance_mensuelle) || [];
    destroy('chart-croissance');
    const ctx = document.getElementById('chart-croissance');
    if (!ctx) return;
    const data = list.map(x => x.taux_croissance);
    chartInstances['chart-croissance'] = new Chart(ctx, {
      type: 'bar',
      data: {
        labels: list.map(x => x.mois),
        datasets: [{
          label: 'Croissance %',
          data,
          backgroundColor: data.map(v => v >= 0 ? colors[1] + 'cc' : colors[3] + 'cc')
        }]
      },
      options: { ...defaultOptions }
    });
  }

  function chartRentabilite() {
    const list = (D.advanced && D.advanced.rentabilite_produit) || [];
    destroy('chart-rentabilite');
    const ctx = document.getElementById('chart-rentabilite');
    if (!ctx) return;
    chartInstances['chart-rentabilite'] = new Chart(ctx, {
      type: 'bar',
      data: {
        labels: list.map(x => x.Produit),
        datasets: [{ label: 'Taux marge %', data: list.map(x => x.Taux_marge), backgroundColor: colors[4] }]
      },
      options: { ...defaultOptions }
    });
  }

  function chartStatutsCredit() {
    const f = D.finance || {};
    destroy('chart-statuts-credit');
    const ctx = document.getElementById('chart-statuts-credit');
    if (!ctx) return;
    const enCours = Math.max(0, (f.nb_credits_actifs || 0) - (f.nb_credits_retard || 0));
    chartInstances['chart-statuts-credit'] = new Chart(ctx, {
      type: 'doughnut',
      data: {
        labels: ['Remboursés', 'En cours', 'En retard', 'Défaut'],
        datasets: [{
          data: [f.nb_credits_rembourses || 0, enCours, f.nb_credits_retard || 0, f.nb_credits_defaut || 0],
          backgroundColor: [colors[1], colors[0], colors[2], colors[3]]
        }]
      },
      options: { ...defaultOptions }
    });
  }

  function chartPar30() {
    const f = D.finance || {};
    destroy('chart-par30');
    const ctx = document.getElementById('chart-par30');
    if (!ctx) return;
    const encours = f.encours_total || 1;
    const par30 = f.par30_montant || 0;
    chartInstances['chart-par30'] = new Chart(ctx, {
      type: 'doughnut',
      data: {
        labels: ['Encours sain', 'PAR 30'],
        datasets: [{ data: [Math.max(0, encours - par30), par30], backgroundColor: [colors[1], colors[3]] }]
      },
      options: { ...defaultOptions }
    });
  }

  function chartRfm() {
    const rfm = (D.advanced && D.advanced.rfm_counts) || {};
    destroy('chart-rfm');
    const ctx = document.getElementById('chart-rfm');
    if (!ctx) return;
    const labels = Object.keys(rfm);
    const data = Object.values(rfm);
    if (!labels.length) return;
    chartInstances['chart-rfm'] = new Chart(ctx, {
      type: 'bar',
      data: {
        labels,
        datasets: [{ label: 'Nombre clients', data, backgroundColor: colors }]
      },
      options: { ...defaultOptions }
    });
  }

  function chartForecast() {
    const list = (D.advanced && D.advanced.forecast) || [];
    destroy('chart-forecast');
    const ctx = document.getElementById('chart-forecast');
    if (!ctx) return;
    if (!list.length) return;
    chartInstances['chart-forecast'] = new Chart(ctx, {
      type: 'bar',
      data: {
        labels: list.map(x => x.mois),
        datasets: [{ label: 'CA prévu (FCFA)', data: list.map(x => x.prev_ca), backgroundColor: colors[5] }]
      },
      options: { ...defaultOptions }
    });
  }

  function initAll() {
    chartExecCa();
    chartExecFinance();
    chartCaEvolution();
    chartCaAgence();
    chartCaCategorie();
    chartCaProduit();
    chartTopClients();
    chartCroissance();
    chartRentabilite();
    chartStatutsCredit();
    chartPar30();
    chartRfm();
    chartForecast();
  }

  window.FINTRADE_charts = {
    init: initAll,
    update: initAll,
    destroy: function (id) { destroy(id); }
  };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initAll);
  } else {
    initAll();
  }
})();
