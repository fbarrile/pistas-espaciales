// Dibujos provisorios que pone el motor: son iguales en todas las misiones.

const svg = (contenido) =>
  `<svg viewBox="0 0 100 100" aria-hidden="true" fill="none" stroke="#22304f" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">${contenido}</svg>`;

export const DIBUJOS = {
  // Personajes
  lumi: svg('<path d="M50 8 L62 36 L92 39 L69 59 L76 90 L50 73 L24 90 L31 59 L8 39 L38 36 Z" fill="#ffd966"/><circle cx="41" cy="50" r="3" fill="#22304f"/><circle cx="59" cy="50" r="3" fill="#22304f"/><path d="M42 60 Q50 67 58 60"/>'),
  bip: svg('<path d="M50 20 V8"/><circle cx="50" cy="8" r="4" fill="#ffd966"/><rect x="16" y="20" width="68" height="50" rx="12" fill="#bcd7f2"/><circle cx="36" cy="42" r="6" fill="#22304f"/><circle cx="64" cy="42" r="6" fill="#22304f"/><path d="M38 57 Q50 64 62 57"/><rect x="32" y="76" width="36" height="18" rx="5" fill="#8fb8e0"/>'),
  // Tipos de misión
  foto: svg('<path d="M12 32 H32 L39 20 H61 L68 32 H88 V80 H12 Z" fill="#ffffff"/><circle cx="50" cy="55" r="15" fill="#bcd7f2"/>'),
  entrega: svg('<path d="M14 34 L50 18 L86 34 V74 L50 90 L14 74 Z" fill="#e9c69a"/><path d="M14 34 L50 50 L86 34 M50 50 V90"/>'),
  rescate: svg('<circle cx="50" cy="50" r="38" fill="#f7a072"/><circle cx="50" cy="50" r="16" fill="#ffffff"/><path d="M23 23 L39 39 M77 23 L61 39 M23 77 L39 61 M77 77 L61 61"/>'),
  reparacion: svg('<path d="M66 12 A22 22 0 0 0 46 42 L14 74 A9 9 0 0 0 27 87 L59 55 A22 22 0 0 0 88 34 L74 42 L60 40 L58 26 Z" fill="#c9d3df"/>'),
  // Viaje
  cohete: svg('<path d="M34 66 L20 84 L36 80 M66 66 L80 84 L64 80" fill="#f7a072"/><path d="M50 6 Q72 28 66 78 H34 Q28 28 50 6 Z" fill="#ffffff"/><circle cx="50" cy="40" r="9" fill="#bcd7f2"/>'),
  plataforma: svg('<path d="M10 86 H90 M22 86 V30 M22 30 L42 44 M22 56 L42 44"/><path d="M48 78 H78"/>'),
  // Botones
  seguir: svg('<path d="M14 50 H82 M56 22 L84 50 L56 78" stroke-width="10"/>'),
  repetir: svg('<path d="M12 38 H30 L52 18 V82 L30 62 H12 Z" fill="#22304f"/><path d="M66 36 Q76 50 66 64 M78 24 Q96 50 78 76" stroke-width="7"/>'),
  candado: svg('<path d="M32 46 V32 A18 18 0 0 1 68 32 V46" stroke-width="7"/><rect x="20" y="46" width="60" height="42" rx="7" fill="#d5d9e0"/>'),
  tilde: svg('<path d="M16 54 L40 78 L84 26" stroke="#1d7a3e" stroke-width="13"/>'),
  misiones: svg('<rect x="12" y="12" width="32" height="32" rx="5" fill="#ffffff"/><rect x="56" y="12" width="32" height="32" rx="5" fill="#ffffff"/><rect x="12" y="56" width="32" height="32" rx="5" fill="#ffffff"/><rect x="56" y="56" width="32" height="32" rx="5" fill="#ffffff"/>'),
};
