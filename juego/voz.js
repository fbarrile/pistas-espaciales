// Voz del juego: los audios de cada frase y, si falta uno, la síntesis de
// voz del navegador, en español.
//
// La voz le dice "astronauta" a quien juega. El juego no pide el nombre: un
// audio no podría decirlo, y algunas voces del navegador mandan el texto a
// internet.

const SIN_NOMBRE = "astronauta";

const sintesis = window.speechSynthesis;
const ORDEN_IDIOMAS = ["es-ar", "es-uy", "es-419", "es-mx", "es-us", "es-co", "es-cl", "es-es"];
// Voces de fantasía de Apple: existen en español, pero se entienden peor.
const VOCES_RARAS = /^(eddy|flo|grandma|grandpa|reed|rocko|sandy|shelley)\b/i;

// Versiones de mejor calidad de una misma voz, si están instaladas.
const VOCES_BUENAS = /(premium|enhanced|mejorada|natural|neural)/i;
const CLAVE_VOZ = "pistas-espaciales:voz-";
// Además de tener otra voz, cada personaje habla en otro tono. Así se
// distinguen aunque el dispositivo tenga una sola voz en español.
const TONOS = { lumi: 1.3, bip: 0.8 };
const REINTENTOS = 2;
// Safari no avisa que empezó una frase si se pide justo después de cortar
// otra (webkit.org/b/238189). Se espera un momento entre las dos cosas.
const PAUSA_TRAS_CORTAR = 250;
const CONTROL = 250; // cada cuánto se mira si está hablando

let turno = 0;
let reloj;
let cortada = 0; // cuándo se cortó la última voz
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

// La que eligió el adulto para ese personaje en este dispositivo. Si no
// eligió, Lumi usa la primera y Bip la segunda. Una voz que usa internet
// no se elige sola si hay otra del dispositivo.
export function vozElegida(personaje) {
  const voces = vocesDisponibles();
  let guardada = null;
  try { guardada = localStorage.getItem(CLAVE_VOZ + personaje); } catch { /* sin almacenamiento */ }
  const elegida = voces.find((v) => v.voiceURI === guardada);
  if (elegida) return elegida;
  const [primera, segunda] = voces;
  const conviene = segunda && (segunda.localService || !primera.localService);
  return (personaje === "bip" && conviene ? segunda : primera) || null;
}

export function elegirVoz(personaje, voiceURI) {
  try { localStorage.setItem(CLAVE_VOZ + personaje, voiceURI); } catch { /* sin almacenamiento */ }
}

export function alCambiarVoces(funcion) {
  sintesis?.addEventListener?.("voiceschanged", funcion);
}

export function ponerNombre(texto) {
  return texto.replaceAll("[nombre]", SIN_NOMBRE);
}

// Una sigla sin vocales, como SLS, se dice letra por letra. En la pantalla
// se sigue viendo la sigla.
const LETRAS = {
  B: "be", C: "ce", D: "de", F: "efe", G: "ge", H: "hache", J: "jota", K: "ka", L: "ele", M: "eme", N: "ene",
  P: "pe", Q: "cu", R: "erre", S: "ese", T: "te", V: "ve", W: "doble ve", X: "equis", Y: "i griega", Z: "zeta",
};
export function deletrearSiglas(texto) {
  // Se miran palabras enteras, con sus tildes: "CR" de "CRÉDITO" no es una sigla.
  return texto.replace(/\p{L}+/gu, (palabra) => (
    /^[B-DF-HJ-NP-TV-Z]{2,}$/.test(palabra) ? [...palabra].map((letra) => LETRAS[letra]).join(", ") : palabra
  ));
}

export function callar() {
  turno += 1;
  clearTimeout(reloj);
  // cancel() también corta la voz de las otras pestañas del navegador: se
  // usa solo si esta está diciendo algo.
  if (enCurso) cortar();
  enCurso = null;
  soltarAudio();
  avisarHabla(false);
}

function cortar() {
  sintesis.cancel();
  cortada = Date.now();
}

// ---------- Audios ----------

const audios = new Map(); // "personaje|texto" → dirección del archivo
const clave = (personaje, texto) => `${personaje}|${ponerNombre(texto)}`;
// Uno solo para todo el juego: Safari deja sonar sin un toque al que ya sonó
// con uno.
const reproductor = new Audio();
reproductor.preservesPitch = true;
// A qué velocidad se escucha cada personaje. Se cambia acá, sin cambiar el
// tono ni volver a pagar los audios. Las eligió Facundo de oído.
const VELOCIDADES = { lumi: 1, bip: 1.08 };
const ESPERA_AUDIO = 6000; // si no empezó, la frase la dice la voz del dispositivo

// Suma audios: [{ personaje, texto, direccion }].
export function sumarAudios(lista) {
  for (const { personaje, texto, direccion } of lista) audios.set(clave(personaje, texto), direccion);
}

// Si alguna parte no tiene audio ni voz, un adulto lee en voz alta.
export function sePuedeDecir(personaje, textos) {
  return Boolean(vozElegida(personaje)) || textos.every((texto) => audios.has(clave(personaje, texto)));
}

function soltarAudio() {
  reproductor.onplaying = reproductor.onended = reproductor.onerror = null;
  reproductor.pause();
}

// ---------- Decir ----------

// Frase por frase: algunos navegadores cortan los textos largos.
function frasesHabladas({ personaje, texto, alEmpezar, alTerminar }) {
  const voz = vozElegida(personaje);
  if (!voz) return [];
  const textos = (ponerNombre(texto).match(/[^.!?]+[.!?]*/g) || []).map((t) => t.trim()).filter(Boolean);
  return textos.map((t, i) => ({
    texto: deletrearSiglas(t),
    voz,
    tono: TONOS[personaje],
    alEmpezar: i === 0 ? alEmpezar : null,
    alTerminar: i === textos.length - 1 ? alTerminar : null,
  }));
}

// partes: [{ personaje, texto, alEmpezar, alTerminar, sinAudio }]. Corta lo que se
// esté diciendo. Con sinAudio se usa la voz del dispositivo aunque haya audio.
//
// Cada parte suena con su audio o, si no tiene, con la voz del dispositivo.
// Las frases se piden de a una. El navegador a veces corta una frase o no
// la empieza, y descarta las que siguen: acá se detecta y se vuelve a decir.
export function decir(partes) {
  callar();
  const miTurno = turno;
  const frases = partes.flatMap((parte) => {
    const direccion = !parte.sinAudio && audios.get(clave(parte.personaje, parte.texto));
    return direccion ? [{ ...parte, direccion }] : frasesHabladas(parte);
  });
  if (!frases.length) return;

  function sonar(n) {
    const { direccion, alEmpezar, alTerminar, ...parte } = frases[n];
    let cerrada = false;
    const cerrar = (seguir) => {
      if (cerrada || miTurno !== turno) return;
      cerrada = true;
      clearTimeout(reloj);
      soltarAudio();
      seguir();
    };
    const terminar = () => cerrar(() => { alTerminar?.(); decirFrase(n + 1, 0); });
    const fallar = () => cerrar(() => {
      const habladas = frasesHabladas({ ...parte, alEmpezar, alTerminar });
      if (!habladas.length) alTerminar?.();
      frases.splice(n, 1, ...habladas);
      decirFrase(n, 0);
    });
    reproductor.onplaying = () => {
      if (cerrada || miTurno !== turno) return;
      clearTimeout(reloj);
      // Solo salta si el audio se trabó.
      const segundos = Number.isFinite(reproductor.duration) ? reproductor.duration : 30;
      reloj = setTimeout(terminar, segundos * 1000 + 4000);
      avisarHabla(true);
      alEmpezar?.();
    };
    reproductor.onended = terminar;
    reproductor.onerror = fallar;
    reloj = setTimeout(fallar, ESPERA_AUDIO);
    // Al cargar un audio, el navegador vuelve a la velocidad por defecto.
    reproductor.defaultPlaybackRate = VELOCIDADES[parte.personaje];
    reproductor.src = direccion;
    reproductor.playbackRate = VELOCIDADES[parte.personaje];
    reproductor.play().catch(fallar);
  }

  function decirFrase(n, intento) {
    if (miTurno !== turno) return;
    if (n === frases.length) {
      enCurso = null;
      return avisarHabla(false);
    }
    if (frases[n].direccion) return sonar(n);
    const { texto, voz, tono, alEmpezar, alTerminar } = frases[n];
    let cerrada = false;
    const cerrar = (seguir) => {
      if (cerrada || miTurno !== turno) return;
      cerrada = true;
      clearTimeout(reloj);
      enCurso = null;
      seguir();
    };
    const terminar = () => cerrar(() => { alTerminar?.(); decirFrase(n + 1, 0); });
    const fallar = (trabada) => {
      if (intento >= REINTENTOS) return terminar();
      cerrar(() => {
        if (trabada) cortar();
        reloj = setTimeout(() => decirFrase(n, intento + 1), PAUSA_TRAS_CORTAR);
      });
    };

    const dicho = new SpeechSynthesisUtterance(texto);
    dicho.voice = voz;
    dicho.lang = voz.lang;
    dicho.rate = 0.85;
    dicho.pitch = tono;
    dicho.onstart = () => {
      if (cerrada || miTurno !== turno) return;
      clearTimeout(reloj);
      // Mucho más de lo que tarda en decirla: solo salta si se trabó.
      reloj = setTimeout(() => fallar(true), 5000 + texto.length * 160);
      avisarHabla(true);
      alEmpezar?.();
    };
    dicho.onend = terminar;
    dicho.onerror = (e) => {
      // Sin un toque previo el navegador no deja hablar: insistir no sirve.
      if (e.error === "not-allowed") return cerrar(callar);
      fallar(false);
    };
    enCurso = dicho;
    // Si el navegador no avisa que empezó, se mira si está hablando: una
    // frase que ya se escuchó no se repite.
    let hablo = 0;
    let espera = 0;
    const controlar = () => {
      espera += CONTROL;
      if (sintesis.speaking) hablo += CONTROL;
      else if (hablo >= texto.length * 25) return terminar();
      if (espera >= (sintesis.speaking ? 5000 + texto.length * 160 : 4000)) return fallar(true);
      reloj = setTimeout(controlar, CONTROL);
    };
    reloj = setTimeout(controlar, CONTROL);
    sintesis.speak(dicho);
  }
  // La primera vez se habla enseguida: Safari lo pide dentro del toque.
  const falta = cortada + PAUSA_TRAS_CORTAR - Date.now();
  if (falta > 0) reloj = setTimeout(() => decirFrase(0, 0), falta);
  else decirFrase(0, 0);
}
