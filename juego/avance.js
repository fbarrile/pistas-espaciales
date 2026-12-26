// Avance del dispositivo: solo los id de las misiones completadas.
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
