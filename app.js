/**
 * FINTRADE SOLUTIONS — Dashboard Application
 * Gestion des onglets et liaison des KPI au DOM
 */

(function () {
  const D = window.FINTRADE_DATA || {};
  const fmt = (n) => {
    if (typeof n !== 'number') return n;
    if (n >= 1e6) return (n / 1e6).toFixed(2) + ' M';
    if (n >= 1e3) return (n / 1e3).toFixed(2) + ' K';
    return n.toFixed(2);
  };
  const fmtMoney = (n) => (typeof n === 'number' ? n.toLocaleString('fr-FR', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) : n);

  function bindExecutif() {
    const e = D.executif || {};
    setText('exec-ca', fmtMoney(e.ca_total) + ' FCFA');
    setText('exec-transactions', (e.nb_transactions_paiement ?? 0).toLocaleString('fr-FR'));
    setText('exec-montant', fmtMoney(e.montant_transactions) + ' FCFA');
    setText('exec-credits', (e.nb_credits_actifs ?? 0).toLocaleString('fr-FR'));
    const ul = document.getElementById('exec-alertes');
    if (ul) {
      ul.innerHTML = (e.alertes || []).map(a => `<li>${escapeHtml(a)}</li>`).join('');
    }
    const meta = document.querySelector('.last-update');
    if (meta && D.generated_at) meta.textContent = 'Dernière MAJ : ' + new Date(D.generated_at).toLocaleString('fr-FR');
  }

  function bindCommerce() {
    const c = D.commerce || {};
    setText('com-ca', fmtMoney(c.ca_total) + ' FCFA');
    setText('com-marge', fmtMoney(c.marge_brute) + ' FCFA');
    setText('com-taux-marge', (c.taux_marge_brute ?? 0) + ' %');
  }

  function bindFinance() {
    const f = D.finance || {};
    setText('fin-defaut', (f.taux_defaut ?? 0) + ' %');
    setText('fin-remboursement', (f.taux_remboursement ?? 0) + ' %');
    setText('fin-interets', fmtMoney(f.revenus_interets) + ' FCFA');
    setText('fin-par30', (f.par30_pct ?? 0) + ' %');
    setText('fin-delai', (f.delai_moyen_paiement_jours ?? 0) + ' jours');
  }

  function setText(id, text) {
    const el = document.getElementById(id);
    if (el) el.textContent = text;
  }

  function escapeHtml(s) {
    const div = document.createElement('div');
    div.textContent = s;
    return div.innerHTML;
  }

  function renderClientsRisque() {
    const list = (D.advanced && D.advanced.clients_risque) || [];
    const container = document.getElementById('table-clients-risque');
    if (!container) return;
    if (!list.length) {
      container.innerHTML = '<p class="text-muted">Aucune donnée. Exécutez advanced_analysis.py puis kpi_analysis.py.</p>';
      return;
    }
    container.innerHTML = `
      <table>
        <thead>
          <tr><th>Client</th><th>Montant</th><th>Retard (j)</th><th>Nb crédits</th></tr>
        </thead>
        <tbody>
          ${list.slice(0, 10).map(r => `
            <tr>
              <td>${escapeHtml(r.Nom || r.ID_Client)}</td>
              <td>${fmtMoney(r.montant_total)}</td>
              <td>${r.retard_max ?? '-'}</td>
              <td>${r.nb_credits ?? '-'}</td>
            </tr>
          `).join('')}
        </tbody>
      </table>
    `;
  }

  // Onglets
  document.querySelectorAll('.tab').forEach(btn => {
    btn.addEventListener('click', function () {
      const id = this.getAttribute('data-dashboard');
      document.querySelectorAll('.tab').forEach(b => b.classList.remove('active'));
      document.querySelectorAll('.dashboard').forEach(d => d.classList.remove('active'));
      this.classList.add('active');
      const panel = document.getElementById('dashboard-' + id);
      if (panel) panel.classList.add('active');
      if (window.FINTRADE_charts && typeof window.FINTRADE_charts.update === 'function') {
        setTimeout(() => window.FINTRADE_charts.update(), 100);
      }
    });
  });

  // Init
  bindExecutif();
  bindCommerce();
  bindFinance();
  renderClientsRisque();

  window.FINTRADE_app = { bindExecutif, bindCommerce, bindFinance, renderClientsRisque, data: D, fmt, fmtMoney };
})();
