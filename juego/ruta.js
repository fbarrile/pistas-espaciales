// Recorrido de arriba: de la Tierra al destino, con una parada por paso.
//
// El camino hecho queda iluminado y cada parada resuelta muestra un tilde.
// Así se ve cuánto falta sin leer.

import { DIBUJOS } from "./dibujos.js";

const TIERRA = `<svg viewBox="0 0 100 100" aria-hidden="true">
  <defs>
    <radialGradient id="mar" cx="0.38" cy="0.32" r="0.75"><stop offset="0" stop-color="#8cc8f5"/><stop offset="0.6" stop-color="#3f86cf"/><stop offset="1" stop-color="#1c4a8c"/></radialGradient>
    <radialGradient id="aire" cx="0.5" cy="0.5" r="0.5"><stop offset="0.8" stop-color="#9fd4ff" stop-opacity="0.7"/><stop offset="1" stop-color="#9fd4ff" stop-opacity="0"/></radialGradient>
    <clipPath id="redondo"><circle cx="50" cy="50" r="40"/></clipPath>
  </defs>
  <circle cx="50" cy="50" r="50" fill="url(#aire)"/>
  <circle cx="50" cy="50" r="40" fill="url(#mar)"/>
  <g clip-path="url(#redondo)">
    <path d="M22 18 Q36 10 46 18 Q44 28 36 32 Q32 40 26 36 Q18 30 22 18 Z M36 44 Q48 44 52 54 Q50 64 44 70 Q42 80 38 82 Q36 66 32 58 Q32 48 36 44 Z M62 30 Q74 26 84 34 V60 Q76 66 72 58 Q64 50 62 42 Z" fill="#6fbf73"/>
    <path d="M12 40 Q30 36 44 40 M54 72 Q68 66 86 72 M50 24 Q62 18 74 22" fill="none" stroke="#ffffff" stroke-opacity="0.75" stroke-width="4" stroke-linecap="round"/>
  </g>
</svg>`;

const NAVE = `<svg viewBox="0 0 160 80" aria-hidden="true">
  <defs>
    <linearGradient id="chapa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="0.55" stop-color="#eef2f8"/><stop offset="1" stop-color="#a9b7cd"/></linearGradient>
    <linearGradient id="fuego" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#fff3c4"/><stop offset="0.4" stop-color="#ffc65c"/><stop offset="1" stop-color="#f58a3c" stop-opacity="0"/></linearGradient>
    <radialGradient id="vidrio" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#d9f0ff"/><stop offset="1" stop-color="#3f86cf"/></radialGradient>
  </defs>
  <path class="fuego" d="M44 30 Q14 32 2 40 Q14 48 44 50 Z" fill="url(#fuego)"/>
  <path d="M62 26 L42 6 H58 L88 22 Z M62 54 L42 74 H58 L88 58 Z" fill="#e8743b"/>
  <path d="M40 30 H52 V50 H40 Z" fill="#59616f"/>
  <path d="M50 24 Q104 14 154 40 Q104 66 50 56 Z" fill="url(#chapa)"/>
  <path d="M124 27.500 Q142 32 154 40 Q142 48 124 52.500 Q130 40 124 27.500 Z" fill="#e8743b"/>
  <circle cx="98" cy="39" r="10" fill="url(#vidrio)" stroke="#59616f" stroke-width="3"/>
  <path d="M62 23 Q68 40 62 57" fill="none" stroke="#8d9bb3" stroke-width="2"/>
</svg>`;

// Estrellas quietas, siempre en el mismo lugar.
const ESTRELLAS = Array.from({ length: 46 }, (_, i) =>
  `<circle cx="${260 + ((i * 197) % 730)}" cy="${6 + ((i * 53) % 88)}" r="${0.6 + (i % 4) * 0.35}"/>`).join("");

const nodo = (clase, html = "") => {
  const elemento = document.createElement("div");
  elemento.className = clase;
  elemento.innerHTML = html;
  return elemento;
};

export function armarRuta(tipo, tramos) {
  const cielo = nodo("ruta-cielo", `<svg viewBox="0 0 1000 100" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g fill="#ffffff">${ESTRELLAS}</g></svg>`);
  const hecho = nodo("hecho");
  const nave = nodo("nave", NAVE);
  const paradas = Array.from({ length: tramos - 1 }, (_, i) => {
    const parada = nodo("parada", DIBUJOS.tilde);
    parada.style.left = `${((i + 1) / tramos) * 100}%`;
    return parada;
  });
  const destino = nodo("destino", DIBUJOS[tipo]);
  const linea = nodo("linea");
  linea.append(hecho, nodo("tierra", TIERRA), ...paradas, destino, nave);
  const ruta = nodo("ruta");
  ruta.setAttribute("role", "img");
  ruta.append(cielo, linea);

  return {
    nodo: ruta,
    avanzar(tramo) {
      // La nave se detiene justo antes de cada parada, para no taparla.
      const lugar = `calc(${(tramo / tramos) * 100}% ${tramo ? "- 11vh" : "+ 12vh"})`;
      nave.style.left = lugar;
      hecho.style.width = lugar;
      paradas.forEach((parada, i) => parada.classList.toggle("resuelta", i < tramo));
      destino.classList.toggle("resuelta", tramo === tramos);
      ruta.ariaLabel = `Ruta: tramo ${tramo} de ${tramos}`;
    },
  };
}
