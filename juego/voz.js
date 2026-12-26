// Voz del juego: la síntesis de voz del navegador, en español.
//
// Privacidad: algunas voces (localService = false) mandan el texto a
// internet. Con una de esas voces nunca se dice el nombre del chico.

export const SIN_NOMBRE = "astronauta";

const sintesis = window.speechSynthesis;
const ORDEN_IDIOMAS = ["es-ar", "es-uy", "es-419", "es-mx", "es-us", "es-co", "es-cl", "es-es"];
// Voces de fantasía de Apple: existen en español, pero se entienden peor.
const VOCES_RARAS = /^(eddy|flo|grandma|grandpa|reed|rocko|sandy|shelley)\b/i;

// Versiones de mejor calidad de una misma voz, si están instaladas.
const VOCES_BUENAS = /(premium|enhanced|mejorada|natural|neural)/i;
const CLAVE_VOZ = "pistas-espaciales:voz";
const REINTENTOS = 2;

let turno = 0;
let reloj;
// Chrome puede descartar una frase a mitad de camino si nadie la referencia.
let enCurso = null;
let avisarHabla = () => {};

// `funcion` recibe true cuando empieza a hablar y false cuando termina.
export function alHablar(funcion) { avisarHabla = funcion; }

function puntaje(voz) {
  const lugar = ORDEN_IDIOMAS.indexOf(voz.lang.toLowerCase().replace("_", "-"));
  return (
    (voz.localService ? 0 : 1000) +
    (VOCES_RARAS.test(voz.name) ? 100 : 0) +
    (VOCES_BUENAS.test(`${voz.name} ${voz.voiceURI}`) ? 0 : 20) +
    (lugar === -1 ? ORDEN_IDIOMAS.length : lugar)
  );
}

// Las voces en español, de la más a la menos conveniente.
export function vocesDisponibles() {
  if (!sintesis) return [];
  const voces = sintesis.getVoices()
    .filter((v) => /^es([-_]|$)/i.test(v.lang))
    .sort((a, b) => puntaje(a) - puntaje(b));
  const claras = voces.filter((v) => !VOCES_RARAS.test(v.name));
  return claras.length ? claras : voces;
}

// La que eligió el adulto en este dispositivo o, si no eligió, la primera.
export function vozElegida() {
  const voces = vocesDisponibles();
  let guardada = null;
  try { guardada = localStorage.getItem(CLAVE_VOZ); } catch { /* sin almacenamiento */ }
  return voces.find((v) => v.voiceURI === guardada) || voces[0] || null;
}

export function elegirVoz(voiceURI) {
  try { localStorage.setItem(CLAVE_VOZ, voiceURI); } catch { /* sin almacenamiento */ }
}

export function alCambiarVoces(funcion) {
  sintesis?.addEventListener?.("voiceschanged", funcion);
}

export function ponerNombre(texto, nombre) {
  return texto.replaceAll("[nombre]", () => nombre || SIN_NOMBRE);
}

export function callar() {
  turno += 1;
  enCurso = null;
  clearTimeout(reloj);
  sintesis?.cancel();
  avisarHabla(false);
}

// partes: [{ texto, alEmpezar, alTerminar }]. Corta lo que se esté diciendo.
//
// Las frases se piden de a una. El navegador a veces corta una frase o no
// la empieza, y descarta las que siguen: acá se detecta y se vuelve a decir.
export function decir(partes, nombre) {
  callar();
  const voz = vozElegida();
  if (!voz) return;

  const miTurno = turno;
  const nombreDicho = voz.localService ? nombre : "";
  const frases = partes.flatMap((parte) => {
    // Frase por frase: algunos navegadores cortan los textos largos.
    const textos = ponerNombre(parte.texto, nombreDicho).match(/[^.!?]+[.!?]*/g) || [];
    return textos.map((texto, i) => ({
      texto: texto.trim(),
      alEmpezar: i === 0 ? parte.alEmpezar : null,
      alTerminar: i === textos.length - 1 ? parte.alTerminar : null,
    }));
  }).filter((frase) => frase.texto);

  function decirFrase(n, intento) {
    if (miTurno !== turno) return;
    if (n === frases.length) return avisarHabla(false);
    const { texto, alEmpezar, alTerminar } = frases[n];
    let cerrada = false;
    const cerrar = (seguir) => {
      if (cerrada || miTurno !== turno) return;
      cerrada = true;
      clearTimeout(reloj);
      seguir();
    };
    const terminar = () => cerrar(() => { alTerminar?.(); decirFrase(n + 1, 0); });
    const fallar = () => {
      if (intento >= REINTENTOS) return terminar();
      cerrar(() => {
        sintesis.cancel();
        reloj = setTimeout(() => decirFrase(n, intento + 1), 200);
      });
    };

    const dicho = new SpeechSynthesisUtterance(texto);
    dicho.voice = voz;
    dicho.lang = voz.lang;
    dicho.rate = 0.85;
    dicho.onstart = () => {
      if (cerrada || miTurno !== turno) return;
      clearTimeout(reloj);
      // Mucho más de lo que tarda en decirla: solo salta si se trabó.
      reloj = setTimeout(fallar, 5000 + texto.length * 160);
      avisarHabla(true);
      alEmpezar?.();
    };
    dicho.onend = terminar;
    dicho.onerror = (e) => {
      // Sin un toque previo el navegador no deja hablar: insistir no sirve.
      if (e.error === "not-allowed") return cerrar(callar);
      fallar();
    };
    enCurso = dicho;
    reloj = setTimeout(fallar, 4000);
    sintesis.speak(dicho);
  }
  decirFrase(0, 0);
}
