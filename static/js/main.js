/**
 * MediCore — Custom JS utilities
 * Base interactivity is handled inline in each template.
 * Add any global, page-agnostic helpers here.
 */

/**
 * Format a date string "YYYY-MM-DD" to a human-readable form.
 * @param {string} dateStr
 * @returns {string} e.g. "13 March 2026"
 */
function formatDate(dateStr) {
    if (!dateStr) return '';
    const opts = { day: 'numeric', month: 'long', year: 'numeric' };
    return new Date(dateStr).toLocaleDateString('en-GB', opts);
}

/**
 * Debounce a function call.
 * @param {Function} fn
 * @param {number} delay ms
 */
function debounce(fn, delay = 300) {
    let timer;
    return (...args) => {
        clearTimeout(timer);
        timer = setTimeout(() => fn(...args), delay);
    };
}

/**
 * Show a toast-style alert at the top of the page.
 * @param {string} message
 * @param {'success'|'danger'|'info'|'warning'} type
 */
function showToast(message, type = 'info') {
    const toast = document.createElement('div');
    toast.className = `flash-alert ${type}`;
    toast.style.cssText = 'position:fixed;top:20px;right:20px;z-index:9999;min-width:280px;animation:fadeInUp 0.3s ease;';
    toast.textContent = message;
    document.body.appendChild(toast);
    setTimeout(() => toast.remove(), 3500);
}
