/**
 * FINTRADE SOLUTIONS — Stockage local (localStorage) pour les tables admin
 * Clés : FINTRADE_clients, FINTRADE_ventes, FINTRADE_paiements, FINTRADE_credits
 */

(function (global) {
  const KEYS = {
    clients: 'FINTRADE_clients',
    ventes: 'FINTRADE_ventes',
    paiements: 'FINTRADE_paiements',
    credits: 'FINTRADE_credits'
  };

  function get(key) {
    try {
      const raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : [];
    } catch (e) {
      return [];
    }
  }

  function set(key, data) {
    try {
      localStorage.setItem(key, JSON.stringify(data));
      return true;
    } catch (e) {
      return false;
    }
  }

  function add(key, row) {
    const data = get(key);
    data.push(row);
    return set(key, data);
  }

  function remove(key, index) {
    const data = get(key);
    if (index < 0 || index >= data.length) return false;
    data.splice(index, 1);
    return set(key, data);
  }

  function exportCSV(key, columns) {
    const data = get(key);
    if (!data.length) return '';
    const header = columns.join(',');
    const rows = data.map(row => columns.map(col => {
      const v = row[col];
      if (v == null) return '';
      const s = String(v);
      return s.includes(',') || s.includes('"') || s.includes('\n') ? '"' + s.replace(/"/g, '""') + '"' : s;
    }).join(','));
    return [header, ...rows].join('\n');
  }

  function downloadCSV(filename, content) {
    const BOM = '\uFEFF';
    const blob = new Blob([BOM + content], { type: 'text/csv;charset=utf-8' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = filename;
    a.click();
    URL.revokeObjectURL(a.href);
  }

  global.FINTRADE_STORAGE = {
    KEYS,
    get: (table) => get(KEYS[table] || table),
    set: (table, data) => set(KEYS[table] || table, data),
    add: (table, row) => add(KEYS[table] || table, row),
    remove: (table, index) => remove(KEYS[table] || table, index),
    exportCSV: (table, columns) => exportCSV(KEYS[table] || table, columns),
    downloadCSV
  };
})(typeof window !== 'undefined' ? window : this);
