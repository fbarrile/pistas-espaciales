// Dibujos provisorios que pone el motor: son iguales en todas las misiones.

const svg = (contenido) =>
  `<svg viewBox="0 0 100 100" aria-hidden="true" fill="none" stroke="#22304f" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">${contenido}</svg>`;

export const DIBUJOS = {
  // Personajes
  lumi: `<svg viewBox="0 0 120 120" aria-hidden="true">
    <defs>
      <radialGradient id="lumi-luz" cx="0.5" cy="0.5" r="0.5"><stop offset="0.45" stop-color="#ffe58a" stop-opacity="0.9"/><stop offset="1" stop-color="#ffe58a" stop-opacity="0"/></radialGradient>
      <radialGradient id="lumi-cuerpo" cx="0.4" cy="0.32" r="0.75"><stop offset="0" stop-color="#fff6c8"/><stop offset="0.5" stop-color="#ffd84d"/><stop offset="1" stop-color="#f5a623"/></radialGradient>
    </defs>
    <circle cx="60" cy="60" r="60" fill="url(#lumi-luz)"/>
    <path d="M60 17 L72.500 43 L101 47 L80 67 L85 96 L60 82 L35 96 L40 67 L19 47 L47.500 43 Z" fill="url(#lumi-cuerpo)" stroke="url(#lumi-cuerpo)" stroke-width="13" stroke-linejoin="round"/>
    <path d="M52 27 Q56 17 62 18" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity="0.85"/>
    <ellipse cx="48" cy="56" rx="6" ry="7.500" fill="#33261a"/><ellipse cx="72" cy="56" rx="6" ry="7.500" fill="#33261a"/>
    <circle cx="50.500" cy="53" r="2.400" fill="#ffffff"/><circle cx="74.500" cy="53" r="2.400" fill="#ffffff"/>
    <ellipse cx="38" cy="67" rx="5.500" ry="3.500" fill="#f58a6b" opacity="0.6"/><ellipse cx="82" cy="67" rx="5.500" ry="3.500" fill="#f58a6b" opacity="0.6"/>
    <path class="boca" d="M51 68 Q60 71 69 68 Q67 79 60 79 Q53 79 51 68 Z" fill="#8c3b2a"/>
  </svg>`,
  bip: `<svg viewBox="0 0 120 120" aria-hidden="true">
    <defs>
      <linearGradient id="bip-metal" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0" stop-color="#f4f9ff"/><stop offset="0.55" stop-color="#bcd7f2"/><stop offset="1" stop-color="#7fa8d6"/></linearGradient>
      <linearGradient id="bip-pantalla" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b3f70"/><stop offset="1" stop-color="#16213f"/></linearGradient>
    </defs>
    <path d="M60 24 V12" stroke="#7088ad" stroke-width="5" stroke-linecap="round"/><circle cx="60" cy="10" r="7" fill="#ffd84d"/>
    <rect x="8" y="42" width="14" height="24" rx="7" fill="#7fa8d6"/><rect x="98" y="42" width="14" height="24" rx="7" fill="#7fa8d6"/>
    <path d="M40 88 H80 L88 116 H32 Z" fill="url(#bip-metal)" stroke="url(#bip-metal)" stroke-width="8" stroke-linejoin="round"/>
    <circle cx="60" cy="102" r="7" fill="#ffd84d"/>
    <rect x="17" y="22" width="86" height="64" rx="22" fill="url(#bip-metal)"/>
    <rect x="26" y="31" width="68" height="46" rx="15" fill="url(#bip-pantalla)"/>
    <ellipse cx="45" cy="49" rx="6.500" ry="8" fill="#9fe3ff"/><ellipse cx="75" cy="49" rx="6.500" ry="8" fill="#9fe3ff"/>
    <circle cx="47.500" cy="46" r="2.200" fill="#ffffff"/><circle cx="77.500" cy="46" r="2.200" fill="#ffffff"/>
    <path class="boca" d="M51 62 Q60 65 69 62 Q67 71 60 71 Q53 71 51 62 Z" fill="#9fe3ff"/>
  </svg>`,
  // Tipos de misión
  foto: svg('<path d="M12 32 H32 L39 20 H61 L68 32 H88 V80 H12 Z" fill="#ffffff"/><circle cx="50" cy="55" r="15" fill="#bcd7f2"/>'),
  entrega: svg('<path d="M14 34 L50 18 L86 34 V74 L50 90 L14 74 Z" fill="#e9c69a"/><path d="M14 34 L50 50 L86 34 M50 50 V90"/>'),
  rescate: svg('<circle cx="50" cy="50" r="38" fill="#f7a072"/><circle cx="50" cy="50" r="16" fill="#ffffff"/><path d="M23 23 L39 39 M77 23 L61 39 M23 77 L39 61 M77 77 L61 61"/>'),
  reparacion: svg('<path d="M66 12 A22 22 0 0 0 46 42 L14 74 A9 9 0 0 0 27 87 L59 55 A22 22 0 0 0 88 34 L74 42 L60 40 L58 26 Z" fill="#c9d3df"/>'),
  busqueda: svg('<path d="M62 62 L86 86" stroke-width="13"/><circle cx="42" cy="42" r="28" fill="#bcd7f2"/><path d="M27 40 Q29 28 41 26" stroke="#ffffff"/>'),
  // Viaje
  cohete: svg('<path d="M34 66 L20 84 L36 80 M66 66 L80 84 L64 80" fill="#f7a072"/><path d="M50 6 Q72 28 66 78 H34 Q28 28 50 6 Z" fill="#ffffff"/><circle cx="50" cy="40" r="9" fill="#bcd7f2"/>'),
  // Botones
  mano: svg('<path d="M94 50 Q94 42 86 42 H54 V38 Q54 30 46 30 H26 Q8 30 8 48 V60 Q8 78 26 78 H50 Q58 78 58 71 Q64 70 63 64 Q68 62 66 58 H86 Q94 58 94 50 Z" fill="#ffffff"/><path d="M42 58 H66 M46 71 H58 M46 64 H63" stroke-width="4"/>'),
  seguir: svg('<path d="M14 50 H82 M56 22 L84 50 L56 78" stroke-width="10"/>'),
  repetir: svg('<path d="M12 38 H30 L52 18 V82 L30 62 H12 Z" fill="#22304f"/><path d="M66 36 Q76 50 66 64 M78 24 Q96 50 78 76" stroke-width="7"/>'),
  candado: svg('<path d="M32 46 V32 A18 18 0 0 1 68 32 V46" stroke-width="7"/><rect x="20" y="46" width="60" height="42" rx="7" fill="#d5d9e0"/>'),
  tilde: svg('<path d="M16 54 L40 78 L84 26" stroke="#1d7a3e" stroke-width="13"/>'),
  // Señala lo que es para quien acompaña a jugar.
  acompanar: svg('<circle cx="34" cy="20" r="13" fill="#ffe59a"/><path d="M16 90 V56 Q16 40 34 40 Q52 40 52 56 V90 Z" fill="#cfe2f5"/><circle cx="76" cy="48" r="10" fill="#ffe59a"/><path d="M63 90 V76 Q63 64 76 64 Q89 64 89 76 V90 Z" fill="#bfe5c6"/><path d="M52 66 L63 76"/>'),
  misiones: svg('<rect x="12" y="12" width="32" height="32" rx="5" fill="#ffffff"/><rect x="56" y="12" width="32" height="32" rx="5" fill="#ffffff"/><rect x="12" y="56" width="32" height="32" rx="5" fill="#ffffff"/><rect x="56" y="56" width="32" height="32" rx="5" fill="#ffffff"/>'),
};
