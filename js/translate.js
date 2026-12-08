// Перевод краткого описания игры на русский по кнопке.
// Используется бесплатный сервис MyMemory (без ключа). Если он недоступен,
// показывается запасная ссылка на Google Переводчик.

const API = "https://api.mymemory.translated.net/get";
const MAX_CHARS = 480; // лимит сервиса на один запрос — 500 байт латиницей
const TIMEOUT_MS = 8000;

export function translateLink(text) {
  return `https://translate.google.com/?sl=en&tl=ru&op=translate&text=${encodeURIComponent(text)}`;
}

async function requestTranslation(text) {
  const ctrl = new AbortController();
  const timer = setTimeout(() => ctrl.abort(), TIMEOUT_MS);
  try {
    const url = `${API}?q=${encodeURIComponent(text.slice(0, MAX_CHARS))}&langpair=en|ru`;
    const res = await fetch(url, { signal: ctrl.signal });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    const out = data && data.responseData && data.responseData.translatedText;
    if (Number(data.responseStatus) !== 200 || !out) throw new Error("empty");
    return out;
  } finally {
    clearTimeout(timer);
  }
}

/**
 * @param {{button: HTMLButtonElement, target: HTMLElement, status: HTMLElement, fallback: HTMLAnchorElement, text: string}} o
 */
export function initTranslate({ button, target, status, fallback, text }) {
  if (!text) { button.hidden = true; return; }
  let translated = null;
  let showing = "original";
  fallback.href = translateLink(text);
  target.lang = "en";

  function show(kind) {
    showing = kind;
    target.textContent = kind === "ru" ? translated : text;
    target.lang = kind === "ru" ? "ru" : "en";
    button.textContent = kind === "ru" ? "Показать оригинал" : "Перевести на русский";
  }

  button.addEventListener("click", async () => {
    status.textContent = "";
    fallback.hidden = true;
    if (translated) { show(showing === "ru" ? "original" : "ru"); return; }
    button.disabled = true;
    button.textContent = "Перевожу…";
    try {
      translated = await requestTranslation(text);
      show("ru");
      status.textContent = "Машинный перевод (MyMemory), возможны неточности.";
    } catch {
      show("original");
      status.textContent = "Не удалось получить перевод. Можно открыть его в Google Переводчике:";
      fallback.hidden = false;
    } finally {
      button.disabled = false;
    }
  });
}
