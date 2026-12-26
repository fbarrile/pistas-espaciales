// Voz del juego: la síntesis de voz del navegador, en español.
//
// Privacidad: algunas voces (localService = false) mandan el texto a
// internet. Con una de esas voces nunca se dice el nombre del chico.

export const SIN_NOMBRE = "astronauta";

const sintesis = window.speechSynthesis;
const ORDEN_IDIOMAS = ["es-ar", "es-uy", "es-419", "es-mx", "es-us", "es-co", "es-cl", "es-es"];
// Voces de fantasía de Apple: existen en español, pero se entienden peor.
const VOCES_RARAS = /^(eddy|flo|grandma|grandpa|reed|rocko|sandy|shelley)\b/i;

let turno = 0;
// Chrome puede descartar una frase a mitad de camino si nadie la referencia.
let enCurso = [];

function puntaje(voz) {
  const lugar = ORDEN_IDIOMAS.indexOf(voz.lang.toLowerCase().replace("_", "-"));
  return (
    (voz.localService ? 0 : 1000) +
    (VOCES_RARAS.test(voz.name) ? 100 : 0) +
    (lugar === -1 ? ORDEN_IDIOMAS.length : lugar)
  );
}

export function vozElegida() {
  if (!sintesis) return null;
  const voces = sintesis.getVoices().filter((v) => /^es([-_]|$)/i.test(v.lang));
  return voces.sort((a, b) => puntaje(a) - puntaje(b))[0] || null;
}

export function alCambiarVoces(funcion) {
  sintesis?.addEventListener?.("voiceschanged", funcion);
}

export function ponerNombre(texto, nombre) {
  return texto.replaceAll("[nombre]", () => nombre || SIN_NOMBRE);
}

export function callar() {
  turno += 1;
  enCurso = [];
  sintesis?.cancel();
}

// partes: [{ texto, alEmpezar, alTerminar }]. Corta lo que se esté diciendo.
export function decir(partes, nombre) {
  callar();
  const voz = vozElegida();
  if (!voz) return;

  const miTurno = turno;
  const nombreDicho = voz.localService ? nombre : "";
  for (const parte of partes) {
    // Frase por frase: algunos navegadores cortan los textos largos.
    const frases = ponerNombre(parte.texto, nombreDicho).match(/[^.!?]+[.!?]*/g) || [];
    frases.forEach((frase, i) => {
      const dicho = new SpeechSynthesisUtterance(frase.trim());
      dicho.voice = voz;
      dicho.lang = voz.lang;
      dicho.rate = 0.85;
      const avisar = (funcion) => () => miTurno === turno && funcion?.();
      if (i === 0) dicho.onstart = avisar(parte.alEmpezar);
      if (i === frases.length - 1) dicho.onend = avisar(parte.alTerminar);
      enCurso.push(dicho);
      sintesis.speak(dicho);
    });
  }
}
