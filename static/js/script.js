// Form validation, copy to clipboard, notifications, etc.
function validateForm(formId) {
    const form = document.getElementById(formId);
    if (!form) return true;
    const inputs = form.querySelectorAll('input[required], select[required], textarea[required]');
    let valid = true;
    inputs.forEach(inp => {
        if (!inp.value.trim()) { inp.style.borderColor = '#dc3545'; valid = false; }
        else { inp.style.borderColor = '#28a745'; }
    });
    return valid;
}

document.addEventListener('DOMContentLoaded', function() {
    // Password match validation
    const pass = document.getElementById('password');
    const confirm = document.getElementById('confirm_password');
    if (pass && confirm) {
        pass.addEventListener('change', function() {
            if (pass.value !== confirm.value) confirm.setCustomValidity('Passwords do not match');
            else confirm.setCustomValidity('');
        });
        confirm.addEventListener('keyup', function() {
            if (pass.value !== confirm.value) confirm.setCustomValidity('Passwords do not match');
            else confirm.setCustomValidity('');
        });
    }
    // Auto-resize textareas
    document.querySelectorAll('textarea').forEach(ta => {
        ta.addEventListener('input', function() { this.style.height = 'auto'; this.style.height = this.scrollHeight + 'px'; });
    });
});

function showNotification(msg, type='info') {
    const div = document.createElement('div');
    div.className = `alert alert-${type}`;
    div.textContent = msg;
    div.style.position = 'fixed'; div.style.top = '20px'; div.style.right = '20px'; div.style.zIndex = '1000';
    div.style.maxWidth = '300px'; div.style.boxShadow = '0 4px 6px rgba(0,0,0,0.1)';
    document.body.appendChild(div);
    setTimeout(() => div.remove(), 3000);
}

function copyToClipboard(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(() => showNotification('Copied!', 'success'));
    } else {
        const ta = document.createElement('textarea');
        ta.value = text;
        document.body.appendChild(ta);
        ta.select();
        try { document.execCommand('copy'); showNotification('Copied!', 'success'); } catch(e) { showNotification('Failed to copy', 'error'); }
        document.body.removeChild(ta);
    }
}