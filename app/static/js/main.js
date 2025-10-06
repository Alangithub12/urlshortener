function copyToClipboard(selector) {
    const el = document.querySelector(selector);
    if (!el) return;
    const text = el.textContent || el.href;
    navigator.clipboard.writeText(text).then(() => {
        alert("Ссылка скопирована!");
    });
}
