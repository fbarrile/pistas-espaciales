// Lo que se guarda en el dispositivo: los id de las misiones completadas y
// los ajustes de sonido.
// Nunca se guarda el nombre.

const CLAVE = "pistas-espaciales:completadas";

export function completadas() {
  try {
    const lista = JSON.parse(localStorage.getItem(CLAVE));
    return new Set(Array.isArray(lista) ? lista : []);
  } catch {
    return new Set();
  }
}

export function completar(id) {
  try {
    localStorage.setItem(CLAVE, JSON.stringify([...completadas().add(id)]));
  } catch {
    // Sin almacenamiento (por ejemplo, en modo privado) se juega igual.
  }
}

export function borrarAvance() {
  try {
    localStorage.removeItem(CLAVE);
  } catch {
    // Nada que borrar.
  }
}

const CLAVE_AJUSTES = "pistas-espaciales:ajustes";

// Devuelve solo los ajustes conocidos que se guardaron bien.
export function leerAjustes() {
  try {
    const { sonido, cuenta } = JSON.parse(localStorage.getItem(CLAVE_AJUSTES)) ?? {};
    return Object.fromEntries(Object.entries({ sonido, cuenta }).filter(([, v]) => typeof v === "boolean"));
  } catch {
    return {};
  }
}

export function guardarAjustes({ sonido, cuenta }) {
  try {
    localStorage.setItem(CLAVE_AJUSTES, JSON.stringify({ sonido, cuenta }));
  } catch {
    // Sin almacenamiento, los ajustes valen hasta cerrar el juego.
  }
}
