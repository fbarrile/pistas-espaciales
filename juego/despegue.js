// Escena del despegue: plataforma, torre, humo y llama. Es igual en todas
// las misiones; el cohete es el de cada misión.
//
// El movimiento está en estilo.css. La escena queda quieta en la
// plataforma hasta que se llama a encender().

import { sonarDespegue } from "./sonido.js";

// Tiene que coincidir con --despegue en estilo.css.
export const SEGUNDOS_DESPEGUE = 8;

const ANCHO = 1300;
const ALTO = 640;
const CENTRO = 650;
const SUELO = 566;
const ALTO_COHETE = 400;

function torre() {
  const x1 = CENTRO - 122;
  const x2 = CENTRO - 72;
  const arriba = 150;
  let cruces = "";
  for (let y = arriba; y < SUELO - 5; y += 52) {
    cruces += `M${x1} ${y} H${x2} M${x1} ${y} L${x2} ${y + 52} M${x2} ${y} L${x1} ${y + 52} `;
  }
  return `
    <g fill="none" stroke="#5d6a80" stroke-width="5" stroke-linecap="round">
      <path d="${cruces}" stroke-width="3"/>
      <path d="M${x1} ${arriba} V${SUELO} M${x2} ${arriba} V${SUELO} M${(x1 + x2) / 2} ${arriba} V96"/>
    </g>
    <g class="brazos" stroke="#5d6a80" stroke-width="7" stroke-linecap="round">
      <path d="M${x2} 226 H${CENTRO - 20} M${x2} 372 H${CENTRO - 20}"/>
    </g>`;
}

// Cada nube de humo: posición inicial, hacia dónde va, tamaño y demora.
function humo(nubes, clase) {
  return nubes
    .map(([x, y, dx, dy, radio, demora, tono]) =>
      `<circle class="${clase}" cx="${x}" cy="${y}" r="${radio}" fill="${tono}" data-dx="${dx}" data-dy="${dy}" data-demora="${demora}"/>`)
    .join("");
}

const HUMO_ATRAS = [];
const HUMO_ADELANTE = [];
for (let i = 0; i < 7; i++) {
  for (const lado of [-1, 1]) {
    HUMO_ATRAS.push([CENTRO, SUELO - 6, lado * (70 + i * 62), -30 - (i % 3) * 22, 92 + (i % 3) * 20, i * 0.28, "url(#humo-gris)"]);
    HUMO_ADELANTE.push([CENTRO, SUELO + 26, lado * (30 + i * 66), -(i % 2) * 14, 80 + (i % 3) * 16, 0.2 + i * 0.3, i % 2 ? "url(#humo-blanco)" : "url(#humo-gris)"]);
  }
}
// Estela que queda en el aire por donde pasó el cohete.
const ESTELA = [];
for (let i = 0; i < 26; i++) {
  const lado = i % 2 ? 1 : -1;
  ESTELA.push([CENTRO + lado * 6, SUELO - 30 - i * 24, lado * (8 + (i % 3) * 7), 10, 50 - i * 0.7, 3.4 + i * 0.125, "url(#humo-blanco)"]);
}

export function armarDespegue(urlCohete) {
  const ancho = ALTO_COHETE / 7;
  const cohete = urlCohete
    ? `<image x="${CENTRO - ancho / 2}" y="${SUELO - 22 - ALTO_COHETE}" width="${ancho}" height="${ALTO_COHETE}"/>`
    : `<path d="M${CENTRO} 250 Q${CENTRO + 60} 330 ${CENTRO + 45} 540 H${CENTRO - 45} Q${CENTRO - 60} 330 ${CENTRO} 250 Z" fill="#ffffff" stroke="#22304f" stroke-width="5"/>`;

  const nodo = document.createElement("div");
  nodo.className = "despegue";
  nodo.innerHTML = `
    <svg viewBox="0 0 ${ANCHO} ${ALTO}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
      <defs>
        <linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stop-color="#4f8fce"/><stop offset="1" stop-color="#d3e6f6"/>
        </linearGradient>
        <linearGradient id="llama" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stop-color="#fff3c4"/><stop offset="0.35" stop-color="#ffc65c"/><stop offset="1" stop-color="#f58a3c" stop-opacity="0"/>
        </linearGradient>
        <radialGradient id="humo-blanco">
          <stop offset="0.45" stop-color="#ffffff"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="humo-gris">
          <stop offset="0.4" stop-color="#e3e8f0"/><stop offset="1" stop-color="#d3dae6" stop-opacity="0"/>
        </radialGradient>
      </defs>
      <rect width="${ANCHO}" height="${ALTO}" fill="url(#cielo)"/>
      <rect y="${SUELO - 26}" width="${ANCHO}" height="26" fill="#7fb0d8"/>
      <rect y="${SUELO}" width="${ANCHO}" height="${ALTO - SUELO}" fill="#a9b88f"/>
      ${torre()}
      ${humo(HUMO_ATRAS, "nube")}
      ${humo(ESTELA, "nube estela")}
      <g class="cohete-sube">
        <path class="llama" d="M${CENTRO - 15} ${SUELO - 26} H${CENTRO + 15} Q${CENTRO + 27} ${SUELO + 40} ${CENTRO} ${SUELO + 130} Q${CENTRO - 27} ${SUELO + 40} ${CENTRO - 15} ${SUELO - 26} Z" fill="url(#llama)"/>
        ${cohete}
      </g>
      <path class="base" d="M${CENTRO - 150} ${SUELO + 24} L${CENTRO - 134} ${SUELO - 8} H${CENTRO - 24} V${SUELO - 22} H${CENTRO + 24} V${SUELO - 8} H${CENTRO + 88} L${CENTRO + 104} ${SUELO + 24} Z" fill="#8792a5" stroke="#5d6a80" stroke-width="4" stroke-linejoin="round"/>
      ${humo(HUMO_ADELANTE, "nube")}
    </svg>`;

  if (urlCohete) nodo.querySelector("image").setAttribute("href", urlCohete);
  // Por código y no con style="": la política de seguridad no permite estilos en el HTML.
  nodo.querySelectorAll(".nube").forEach((nube) => {
    nube.style.setProperty("--dx", `${nube.dataset.dx}px`);
    nube.style.setProperty("--dy", `${nube.dataset.dy}px`);
    nube.style.setProperty("--demora", `${nube.dataset.demora}s`);
  });

  return {
    nodo,
    encender(conSonido) {
      nodo.classList.add("encendido");
      if (conSonido) sonarDespegue(SEGUNDOS_DESPEGUE);
    },
  };
}
