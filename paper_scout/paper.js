// Restore the public HTML rendered by the site generator at the pinned revision.
// Never insert a response that differs from the HTML validated before publication.
(async () => {
  const main = document.querySelector("main");
  const link = document.getElementById("record");
  const status = document.getElementById("status");
  status.textContent = "Loading full details…";
  try {
    const response = await fetch(link.href.replace(/\.json$/, ".html"), {
      credentials: "omit", redirect: "error", referrerPolicy: "no-referrer",
      signal: AbortSignal.timeout(15000)
    });
    if (!response.ok) throw Error();
    const bytes = await response.arrayBuffer();
    const digest = new Uint8Array(await crypto.subtle.digest("SHA-256", bytes));
    const hex = Array.from(digest, b => b.toString(16).padStart(2, "0")).join("");
    if (hex !== main.dataset.sha) throw Error();
    const doc = new DOMParser().parseFromString(new TextDecoder().decode(bytes), "text/html");
    const detail = doc.querySelector("main");
    const links = detail.querySelectorAll('a[href$=".json"]');
    if (!links.length) throw Error();
    for (const a of links) {
      if (a.getAttribute("href") === link.pathname.split("/").pop()) a.href = link.href;
    }
    const restored = document.importNode(detail, true);
    const notes = main.querySelector("#reading-notes");
    if (notes) restored.querySelector("header")?.after(notes);
    main.replaceWith(restored);
    if (location.hash) document.getElementById(location.hash.slice(1))?.scrollIntoView();
  } catch {
    status.textContent = "The full view is unavailable. Use the complete record linked above.";
  }
})();
