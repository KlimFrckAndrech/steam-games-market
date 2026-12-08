// Переключение описания игры между оригиналом (английский) и переводом на русский.
// Перевод хранится заранее в данных (поле descRu), внешние сервисы не используются.

/**
 * @param {{button: HTMLButtonElement, target: HTMLElement, note: HTMLElement, text: string, textRu: string}} o
 */
export function initTranslate({ button, target, note, text, textRu }) {
  if (!text || !textRu) { button.closest(".game-hero__translate").hidden = true; return; }
  let showing = "original";
  target.lang = "en";

  button.addEventListener("click", () => {
    showing = showing === "original" ? "ru" : "original";
    const ru = showing === "ru";
    target.textContent = ru ? textRu : text;
    target.lang = ru ? "ru" : "en";
    button.textContent = ru ? "Показать оригинал" : "Перевести на русский";
    note.textContent = ru ? "Машинный перевод, возможны неточности." : "";
  });
}
