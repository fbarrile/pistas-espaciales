// Carga del índice y de los paquetes de misión.
//
// No repite el validador (validador/paquete.py): solo revisa el formato y
// los campos que el motor va a leer.

// El 2 sumó el tipo de misión "busqueda".
const FORMATOS = [1, 2];
const FORMATO_INDICE = 1;
export const TIPOS = {
  foto: { palabra: "Foto", accion: "Sacar la foto" },
  entrega: { palabra: "Entrega", accion: "Entregar" },
  rescate: { palabra: "Rescate", accion: "Rescatar" },
  reparacion: { palabra: "Reparación", accion: "Reparar" },
  busqueda: { palabra: "Búsqueda", accion: "Encontrar" },
};

const esTexto = (v) => typeof v === "string" && v.trim() !== "";

async function traerJson(url) {
  const respuesta = await fetch(url, { cache: "no-cache" });
  if (!respuesta.ok) throw new Error(`No se pudo leer ${url.pathname} (${respuesta.status})`);
  return respuesta.json();
}

function revisar(m) {
  if (!FORMATOS.includes(m?.formato)) return `formato desconocido (${m?.formato})`;
  if (!Object.hasOwn(TIPOS, m.tipo)) return `tipo desconocido (${m.tipo})`;
  const f = m.llegada?.figurita;
  const textos = [
    m.id, m.titulo, m.nave, m.inicio?.objetivo, m.inicio?.nave,
    m.llegada?.accion, m.llegada?.imagen, m.llegada?.cierre, m.llegada?.porque_nave,
    f?.palabra, f?.dato, f?.imagen,
  ];
  if (!textos.every(esTexto)) return "faltan textos del Inicio o de la Llegada";
  const pasos = m.pistas?.pasos;
  if (!Array.isArray(pasos) || pasos.length === 0) return "faltan los pasos";
  const pasoCompleto = (p) =>
    esTexto(p?.pista_narrada) &&
    Array.isArray(p.opciones) &&
    p.opciones.every((o) => esTexto(o?.texto) && esTexto(o?.devolucion)) &&
    p.opciones[p.indice_correcto] !== undefined;
  return pasos.every(pasoCompleto) ? null : "hay un paso incompleto";
}

// Devuelve { mision, asset, audios }. asset() resuelve una ruta del paquete.
export async function cargarPaquete(direccion, desde = location.href) {
  const base = new URL(direccion.endsWith("/") ? direccion : `${direccion}/`, desde);
  if (base.origin !== location.origin) {
    throw new Error("La misión tiene que estar en el mismo sitio que el juego");
  }
  const mision = await traerJson(new URL("mision.json", base));
  const problema = revisar(mision);
  if (problema) throw new Error(`La misión no se puede jugar: ${problema}`);

  const asset = (ruta) => {
    if (!esTexto(ruta)) return null;
    const url = new URL(ruta, base);
    return url.href.startsWith(base.href) ? url.href : null;
  };
  // Un audio con datos incompletos se ignora: esa frase la dice la voz del dispositivo.
  const audios = (Array.isArray(mision.audios) ? mision.audios : [])
    .filter((a) => esTexto(a?.personaje) && esTexto(a.texto) && asset(a.archivo))
    .map(({ personaje, texto, archivo }) => ({ personaje, texto, direccion: asset(archivo) }));
  return { mision, asset, audios };
}

// Devuelve las misiones en orden. Las que todavía no existen no traen paquete.
export async function cargarIndice(direccion) {
  const url = new URL(direccion, location.href);
  const indice = await traerJson(url);
  if (indice?.formato !== FORMATO_INDICE || !Array.isArray(indice.misiones)) {
    throw new Error("El índice de misiones no tiene el formato esperado");
  }
  return Promise.all(
    indice.misiones.map(async (entrada) => ({
      ...entrada,
      paquete: entrada.id ? await cargarPaquete(entrada.id, url) : null,
    })),
  );
}
