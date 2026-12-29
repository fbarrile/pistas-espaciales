// Motor de Pistas Espaciales: reproduce cualquier paquete de misión válido.
//
// Recorrido: portada → presentación → elegir misión → Inicio → Pistas → Llegada → cierre.
// Nada avanza solo: cada cambio de pantalla lo pide un toque.

import { AUDIOS_DEL_MOTOR } from "./audios.js";
import { borrarAvance, completadas, completar, guardarAjustes, leerAjustes } from "./avance.js";
import { armarDespegue, SEGUNDOS_DESPEGUE } from "./despegue.js";
import { prepararSonido } from "./sonido.js";
import { DIBUJOS } from "./dibujos.js";
import { cargarIndice, cargarPaquete, TIPOS } from "./paquete.js";
import { armarRuta } from "./ruta.js";
import {
  alCambiarVoces, alHablar, callar, decir, elegirVoz, ponerNombre, sePuedeDecir, sumarAudios, vocesDisponibles, vozElegida,
} from "./voz.js";

const INDICE = "../misiones/indice.json";

const raiz = document.getElementById("pantalla");
const ajustes = { sonido: true, cuenta: false, ...leerAjustes() };
let misiones = []; // vacío cuando se abre una sola misión con ?paquete=
let suelta = null;
let actual = null; // { paquete, entrada }

// ---------- Ayudas para armar la pantalla ----------

function crear(etiqueta, { clase, texto, dibujo, ...propiedades } = {}, ...hijos) {
  const nodo = document.createElement(etiqueta);
  if (clase) nodo.className = clase;
  if (dibujo) nodo.innerHTML = DIBUJOS[dibujo]; // solo dibujos propios del motor
  if (texto !== undefined) nodo.append(texto);
  Object.assign(nodo, propiedades);
  nodo.append(...hijos.filter(Boolean));
  return nodo;
}

const dibujo = (nombre, clase = "dibujo") => crear("span", { clase, dibujo: nombre });

const boton = (clase, nombreDibujo, texto, onclick) =>
  crear("button", { type: "button", clase: `boton ${clase}`, onclick }, nombreDibujo && dibujo(nombreDibujo), crear("span", { texto }));

function mostrar(clase, ...hijos) {
  callar();
  clearTimeout(relojLectura);
  sacarGuia();
  raiz.className = clase;
  raiz.replaceChildren(...hijos.filter(Boolean));
  raiz.scrollTop = 0;
}

const armarRepetir = (funcion) => boton("amarillo repetir", "repetir", "Repetir", funcion);

// Dice las partes con la voz de ese personaje.
const hablar = (personaje, ...partes) =>
  decir(partes.map((p) => ({ personaje, ...(typeof p === "string" ? { texto: p } : p) })));

// ---------- Guía: qué hay que tocar para avanzar ----------

// Cuando el personaje termina de hablar, se marca lo que se puede tocar y
// el personaje lo dice. Si nadie toca, lo repite una sola vez: después
// espera en silencio, sin apurar.
const ESPERA_GUIA = 10000;
const BOTON_VERDE = "Tocá el botón verde.";
let guia = null; // { nodos: () => [...], frase, yaDicha }
let terminoDeHablar = null; // el personaje que terminó de hablar, o null si sigue
let relojGuia;
let relojLectura; // sin voz: lo que se tarda en leer el texto

function desmarcar() {
  clearTimeout(relojGuia);
  document.querySelectorAll(".invita").forEach((n) => n.classList.remove("invita"));
}

function sacarGuia() {
  desmarcar();
  guia = null;
}

// `yaDicha`: el texto de la pantalla ya cuenta qué hay que tocar.
function guiar(nodos, frase, { yaDicha = false } = {}) {
  desmarcar();
  guia = { nodos, frase, yaDicha };
  if (terminoDeHablar) invitar();
}

const marcar = () => guia?.nodos().forEach((n) => n.classList.add("invita"));

function invitar() {
  if (!guia || document.hidden) return;
  const personaje = terminoDeHablar;
  marcar();
  if (!guia.yaDicha) hablar(personaje, guia.frase);
  relojGuia = setTimeout(() => hablar(personaje, guia.frase), ESPERA_GUIA);
}

// Como hablar(), y al terminar muestra qué se puede tocar.
function narrar(personaje, ...partes) {
  desmarcar();
  clearTimeout(relojLectura);
  terminoDeHablar = null;
  const terminar = () => { terminoDeHablar = personaje; invitar(); };
  const textos = partes.map((p) => p.texto ?? p);
  if (!sePuedeDecir(personaje, textos)) {
    // Sin voz, un adulto lee: se espera lo que tarda en leerlo.
    const largo = textos.join(" ").length;
    relojLectura = setTimeout(terminar, 1500 + largo * 60);
    return;
  }
  const ultima = partes.pop();
  const parte = typeof ultima === "string" ? { texto: ultima } : ultima;
  hablar(personaje, ...partes, { ...parte, alTerminar: () => { parte.alTerminar?.(); terminar(); } });
}

// ---------- Portada ----------

const paquetesJugables = () => (suelta ? [suelta] : misiones.map((m) => m.paquete).filter(Boolean));

// El toque en JUGAR hace falta: sin uno, el navegador no deja sonar la voz.
function portada() {
  const hayBorrador = paquetesJugables().some((p) => p.mision.estado === "borrador");
  mostrar("portada",
    crear("div", { clase: "centro-portada" },
      dibujo("lumi", "personaje"),
      crear("div", { clase: "entrada" },
        crear("h1", { texto: "Pistas Espaciales" }),
        boton("verde", "seguir", "Jugar", () => presentar(0))),
      dibujo("bip", "personaje")),
    crear("div", { clase: "pie" },
      crear("div", {},
        hayBorrador && crear("p", { clase: "borrador", texto: "BORRADOR: no mostrar a chicos fuera de una prueba." }),
        crear("p", { texto: "Voces generadas con elevenlabs.io" })),
      paraQuienAcompana(portada)));
}

const paraQuienAcompana = (volver) =>
  botonSostenido("Para quien acompaña: mantener apretado", () => pantallaAdulto(volver));

// ---------- Pantalla del adulto ----------

const GUIA = [
  ["Antes de empezar", "Contale que van a viajar al espacio y a responder preguntas. Una misión dura entre 5 y 10 minutos. Probá el volumen."],
  ["Durante la misión", "Lumi y Bip leen todo en voz alta. El juego espera, sin límite de tiempo. Si una respuesta no es la correcta, Bip cuenta algo sobre ella y se elige de nuevo. No hace falta ayudar enseguida."],
  ["Para terminar", "Cada misión termina con una foto real. Es un buen momento para conversar sobre lo que vieron, y para parar o elegir otra misión."],
];

// `volver` es la pantalla desde la que se entró.
function pantallaAdulto(volver) {
  const casilla = (clave, texto) =>
    crear("label", { clase: "casilla" },
      crear("span", { texto }),
      crear("input", {
        type: "checkbox", checked: ajustes[clave],
        onchange: (e) => { ajustes[clave] = e.target.checked; guardarAjustes(ajustes); },
      }));
  // Elegir la voz del dispositivo sirve solo si alguna misión no trae audios.
  const usaVozDelDispositivo = paquetesJugables().some((p) => !p.audios.length);

  mostrar("adulto",
    crear("div", { clase: "encabezado" },
      dibujo("acompanar"),
      crear("h1", { texto: "Para quien acompaña" }),
      boton("verde", null, "Volver al juego", volver)),
    crear("div", { clase: "columnas" },
      crear("section", {},
        crear("h2", { texto: "Guía rápida" }),
        ...GUIA.flatMap(([titulo, texto]) => [crear("h3", { texto: titulo }), crear("p", { texto })])),
      crear("section", {},
        crear("h2", { texto: "Ajustes" }),
        boton("amarillo", "repetir", "Probar el volumen", () => decir(SALUDOS)),
        casilla("sonido", "Sonido suave en el despegue"),
        casilla("cuenta", "Cuenta regresiva antes del despegue"),
        ...(usaVozDelDispositivo ? elegirVoces() : []),
        !suelta && completadas().size > 0 && controlBorrar())));
}

const SALUDOS = [
  { personaje: "lumi", texto: "Hola, [nombre]. Soy Lumi." },
  { personaje: "bip", texto: "Hola, [nombre]. Soy Bip." },
];

// Las voces del dispositivo, para las misiones que todavía no tienen audios.
function elegirVoces() {
  const aviso = crear("p", { clase: "aviso", hidden: true, texto: "Este dispositivo no tiene una voz en español. Vas a tener que leer en voz alta los textos de las misiones sin audios." });
  const listas = SALUDOS.map((saludo) => {
    const lista = crear("select", {
      id: `voz-${saludo.personaje}`,
      onchange: () => { elegirVoz(saludo.personaje, lista.value); revisar(); decir([{ ...saludo, sinAudio: true }]); },
    });
    return { personaje: saludo.personaje, lista };
  });
  const campos = crear("div", { clase: "voces" },
    crear("p", { clase: "detalle", texto: "Algunas misiones todavía usan la voz del dispositivo:" }),
    ...listas.map(({ personaje, lista }) =>
      crear("label", { clase: "campo", htmlFor: lista.id }, crear("span", { texto: { lumi: "Voz de Lumi", bip: "Voz de Bip" }[personaje] }), lista)));
  const revisar = () => {
    const elegidas = listas.map(({ personaje }) => vozElegida(personaje));
    listas.forEach(({ lista }, i) => lista.replaceChildren(...vocesDisponibles().map((v) =>
      crear("option", { value: v.voiceURI, selected: v === elegidas[i], texto: nombreDeVoz(v) }))));
    const hay = elegidas.every(Boolean);
    campos.hidden = !hay;
    aviso.hidden = hay;
  };
  setTimeout(revisar, vocesDisponibles().length ? 0 : 800); // las voces pueden tardar en cargar
  alCambiarVoces(revisar);
  return [campos, aviso];
}

// "Paulina · México". Las que usan internet lo dicen.
function nombreDeVoz(voz) {
  const region = voz.lang.split(/[-_]/)[1];
  let pais = region || "";
  try { pais = region ? new Intl.DisplayNames(["es"], { type: "region" }).of(region) : ""; } catch { /* queda el código */ }
  return [voz.name.replace(/\s*\(.*$/, (resto) => (/premium|enhanced|mejorada/i.test(resto) ? " (mejorada)" : "")), pais, voz.localService ? "" : "usa internet"]
    .filter(Boolean).join(" · ");
}

function controlBorrar() {
  const caja = crear("div", { clase: "borrar" });
  const inicial = () =>
    caja.replaceChildren(boton("discreto", null, "Borrar el avance", () => {
      caja.replaceChildren(
        crear("p", { texto: "¿Borrar qué misiones se completaron en este dispositivo?" }),
        boton("discreto", null, "Sí, borrar", () => { borrarAvance(); caja.replaceChildren(crear("p", { texto: "El avance se borró." })); }),
        boton("discreto", null, "No", inicial));
    }));
  inicial();
  return caja;
}

// ---------- Presentación de los personajes ----------

// Se muestra siempre: cada vez puede jugar otra persona.
const PRESENTACION = [
  ["lumi", "¡Hola, [nombre]! Soy Lumi. Soy una estrellita. Vamos a hacer misiones. Una misión es un viaje para ayudar."],
  ["bip", "¡Hola! Soy Bip. Soy un robot. Yo te doy las pistas y viajo con vos por el espacio."],
];

function presentar(n) {
  if (n === PRESENTACION.length) return suelta ? jugar(suelta, null) : pantallaMisiones();
  const [personaje, texto] = PRESENTACION[n];
  const lugarSeguir = crear("div", { clase: "lugar-seguir" },
    dibujo("mano", "mano"), boton("verde", "seguir", "Seguir", () => presentar(n + 1)));
  mostrar("presentacion",
    armarGlobo(personaje, texto).nodo,
    crear("div", { clase: "pie" },
      armarRepetir(() => narrar(personaje, texto)), lugarSeguir));
  terminoDeHablar = null;
  guiar(() => [lugarSeguir], BOTON_VERDE);
  narrar(personaje, texto);
}

// ---------- Elegir misión ----------

function estadoDe(i) {
  const hechas = completadas();
  if (!misiones[i].paquete) return "no-lista";
  if (hechas.has(misiones[i].id)) return "completada";
  return i === 0 || hechas.has(misiones[i - 1].id) ? "disponible" : "bloqueada";
}

const POR_TRAMO = 5;
const SOSTENER = 1200; // lo mismo que dura .sostenido en estilo.css

function pantallaMisiones() {
  const orden = "Tocá un dibujo para empezar.";
  const invitacion = `¡Vamos a viajar al espacio, [nombre]! ${orden}`;
  const globo = armarGlobo("lumi", invitacion);

  const armarMision = (m, i) => {
    const estado = estadoDe(i);
    const gris = estado === "no-lista" || estado === "bloqueada";
    const tocar = () => {
      if (!gris) return jugar(m.paquete, m);
      const pendiente = misiones.findIndex((_, j) => estadoDe(j) === "disponible");
      const texto = estado === "no-lista" || pendiente === -1
        ? "Esta misión todavía no está lista."
        : `Primero hacemos la Misión ${pendiente + 1}.`;
      globo.cambiar("bip", texto);
      narrar("bip", texto);
    };
    const nota = { "no-lista": "Todavía no está lista", bloqueada: "Bloqueada", completada: "Completada", disponible: "" }[estado];
    // El dibujo del encargo, nunca el del destino: adelantaría una respuesta.
    const imagen = m.paquete?.asset(m.paquete.mision.inicio.vista);
    return crear("button", { type: "button", clase: `mision ${estado}`, onclick: tocar },
      crear("span", { clase: "foto" },
        imagen ? crear("img", { src: imagen, alt: "" }) : dibujo(m.tipo),
        (gris || estado === "completada") && crear("span", { clase: "marca" }, dibujo(gris ? "candado" : "tilde"), crear("span", { clase: "oculto", texto: nota }))),
      crear("span", { clase: "numero", texto: `Misión ${i + 1}` }),
      crear("span", { clase: "titulo", texto: m.titulo }));
  };

  // El camino muestra siempre hasta cinco misiones. Si hay más, se pasa de
  // tramo con las flechas, sin deslizar.
  const tramos = Math.ceil(misiones.length / POR_TRAMO);
  const camino = crear("div", { clase: "camino" });
  const navegacion = crear("div", { clase: "tramos" });
  const verTramo = (n) => {
    const desde = n * POR_TRAMO;
    const botones = misiones.slice(desde, desde + POR_TRAMO).map((m, i) => armarMision(m, desde + i));
    camino.innerHTML = dibujarCamino(botones.length, n > 0, n < tramos - 1); // solo números propios
    camino.append(...botones);
    if (tramos > 1) {
      const flecha = (clase, nombre, a) => {
        const b = boton(`flecha ${clase}`, "seguir", "", () => verTramo(a));
        b.ariaLabel = nombre;
        b.disabled = a < 0 || a >= tramos;
        return b;
      };
      navegacion.replaceChildren(
        flecha("atras", "Misiones anteriores", n - 1),
        crear("span", { clase: "puntos" },
          crear("span", { clase: "oculto", texto: `Parte ${n + 1} de ${tramos}` }),
          ...Array.from({ length: tramos }, (_, k) => crear("span", { clase: k === n ? "punto aca" : "punto" }))),
        flecha("adelante", "Misiones siguientes", n + 1));
    }
    const jugables = botones.filter((b) => b.matches(".disponible, .completada"));
    if (jugables.length) guiar(() => jugables, orden, { yaDicha: true });
    else sacarGuia();
  };

  mostrar("misiones",
    globo.nodo,
    camino,
    crear("div", { clase: "pie" },
      armarRepetir(() => { globo.cambiar("lumi", invitacion); narrar("lumi", invitacion); }),
      navegacion,
      paraQuienAcompana(pantallaMisiones)));
  terminoDeHablar = null;
  // Se abre donde está la próxima misión o, si no queda ninguna, la última.
  const proxima = misiones.findIndex((_, i) => estadoDe(i) === "disponible");
  const ultima = misiones.filter((m) => m.paquete).length - 1; // se publican en orden
  verTramo(Math.floor((proxima === -1 ? ultima : proxima) / POR_TRAMO));
  narrar("lumi", invitacion);
}

// La línea que une las misiones. Los puntos coinciden con el centro de cada
// dibujo: ver .mision en estilo.css.
function dibujarCamino(cantidad, vieneDeAntes, sigue) {
  const centros = Array.from({ length: cantidad }, (_, i) => [10 + i * 20, i % 2 ? 6 : 36]);
  if (vieneDeAntes) centros.unshift([-3, 21]);
  if (sigue) centros.push([103, 21]);
  const linea = centros.map(([x, y], i) => {
    if (i === 0) return `M${x} ${y}`;
    const [xa, ya] = centros[i - 1];
    const medio = (xa + x) / 2;
    return `C${medio} ${ya} ${medio} ${y} ${x} ${y}`;
  }).join(" ");
  return `<svg class="huella" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="${linea}"/></svg>`;
}

// Se activa solo si se mantiene apretado, para que nadie salga sin querer.
// Con teclado o lector de pantalla alcanza con activarlo.
function botonSostenido(texto, funcion) {
  let reloj;
  const b = boton("discreto sostenido", "acompanar", texto, (e) => { if (e.detail === 0) funcion(); });
  const soltar = () => { clearTimeout(reloj); b.classList.remove("apretado"); };
  b.onpointerdown = () => {
    soltar();
    b.classList.add("apretado");
    reloj = setTimeout(() => { soltar(); funcion(); }, SOSTENER);
  };
  b.onpointerup = b.onpointerleave = b.onpointercancel = soltar;
  b.oncontextmenu = (e) => e.preventDefault();
  return b;
}

// ---------- Escena de una misión ----------

function armarGlobo(personaje, texto) {
  const quien = dibujo(personaje, "personaje");
  const nombre = crear("span", { clase: "nombre-personaje", texto: personaje });
  const parrafo = crear("p", { texto: ponerNombre(texto) });
  return {
    nodo: crear("div", { clase: "globo" },
      crear("div", { clase: "quien" }, quien, nombre),
      crear("div", { clase: "bocadillo" }, parrafo)),
    cambiar(nuevo, nuevoTexto) {
      if (nombre.textContent !== nuevo) quien.innerHTML = DIBUJOS[nuevo];
      nombre.textContent = nuevo;
      parrafo.textContent = ponerNombre(nuevoTexto);
    },
  };
}

// Una sola escena por misión: la ruta, la vista y los botones quedan
// siempre en el mismo lugar, y solo cambia lo de adentro.
let escena;

function armarEscena({ mision, asset }) {
  const tramos = mision.pistas.pasos.length + 1;
  const ruta = armarRuta(mision.tipo, tramos);

  const vista = crear("div", { clase: "vista" });
  const panel = crear("div", { clase: "panel" });
  const opciones = crear("div", { clase: "opciones" });
  const lugarSeguir = crear("div", { clase: "lugar-seguir" });
  let repetir = () => {};

  mostrar("escena", ruta.nodo,
    crear("div", { clase: "centro" }, vista, panel),
    opciones,
    crear("div", { clase: "pie" }, armarRepetir(() => repetir()), lugarSeguir));

  let vistaActual = null;
  escena = {
    panel, opciones,
    avanzar: ruta.avanzar,
    // Cambia la imagen acercándose despacio.
    ver(rutaAsset, clase = "") {
      const url = asset(rutaAsset);
      if (!url || url === vistaActual) return;
      const vieja = vista.querySelector("img:not(.sale)");
      vistaActual = url;
      vista.querySelectorAll(".dibujo-grande, .despegue, .sale").forEach((n) => n.remove());
      vista.append(crear("img", { src: url, alt: "", clase: `${clase} ${vieja ? "entra" : ""}` }));
      if (vieja) {
        vieja.className = "sale";
        setTimeout(() => vieja.remove(), 3200);
      }
    },
    verDibujo(nodo) {
      vistaActual = null;
      vista.replaceChildren(nodo);
    },
    // Muestra un texto, lo dice y define qué hace REPETIR.
    contar(personaje, texto, { extra, callado } = {}) {
      const globo = armarGlobo(personaje, texto);
      panel.replaceChildren(...[globo.nodo, extra].filter(Boolean));
      opciones.replaceChildren();
      opciones.hidden = true;
      repetir = () => narrar(personaje, texto);
      sacarGuia();
      terminoDeHablar = null;
      if (!callado) narrar(personaje, texto);
      return globo;
    },
    seguir(funcion, texto = "Seguir", nombreDibujo = "seguir", opcionesGuia) {
      sacarGuia();
      if (!funcion) return lugarSeguir.replaceChildren();
      const verde = boton("verde", nombreDibujo, texto, funcion);
      lugarSeguir.replaceChildren(dibujo("mano", "mano"), verde);
      guiar(() => [lugarSeguir], BOTON_VERDE, opcionesGuia);
    },
    definirRepetir(funcion) { repetir = funcion; },
  };
}

function jugar(paquete, entrada) {
  actual = { ...paquete, entrada };
  armarEscena(paquete);
  escena.avanzar(0);
  inicioObjetivo();
}

// ---------- Etapa Inicio ----------

function inicioObjetivo() {
  const { mision } = actual;
  const vista = mision.inicio.vista || mision.pistas.pasos[0].vista;
  if (vista) escena.ver(vista);
  const tipo = crear("div", { clase: "tipo" }, dibujo(mision.tipo), crear("span", { texto: TIPOS[mision.tipo].palabra }));
  escena.contar("lumi", mision.inicio.objetivo, { extra: tipo });
  escena.seguir(inicioNave);
}

function mostrarNave() {
  const imagen = actual.asset(actual.mision.nave_imagen);
  escena.verDibujo(crear("div", { clase: "dibujo-grande" },
    imagen ? crear("img", { src: imagen, alt: "" }) : dibujo("cohete"),
    crear("span", { texto: actual.mision.nave })));
}

function inicioNave() {
  // El cohete ya está en la plataforma: despegar mueve esta misma escena.
  actual.despegue = armarDespegue(actual.asset(actual.mision.nave_imagen));
  escena.verDibujo(actual.despegue.nodo);
  escena.contar("bip", `${actual.mision.inicio.nave} Tocá el botón DESPEGAR cuando quieras.`);
  escena.seguir(cuentaRegresiva, "Despegar", "cohete", { yaDicha: true });
}

function cuentaRegresiva() {
  if (ajustes.sonido) prepararSonido();
  if (!ajustes.cuenta) return despegar();
  escena.seguir(null);
  const globo = escena.contar("bip", "3");
  // Cada número dura lo mismo, con voz o sin voz.
  setTimeout(() => { globo.cambiar("bip", "2"); hablar("bip", "2"); }, 1500);
  setTimeout(() => { globo.cambiar("bip", "1"); hablar("bip", "1"); }, 3000);
  setTimeout(despegar, 4500);
}

function despegar() {
  escena.seguir(null);
  escena.contar("bip", "Despegamos.");
  actual.despegue.encender(ajustes.sonido);
  setTimeout(() => escena.seguir(() => paso(0)), SEGUNDOS_DESPEGUE * 1000);
}

// ---------- Etapa Pistas ----------

function paso(n) {
  const { mision } = actual;
  const { vista, pista_narrada: pista, opciones, indice_correcto: correcta } = mision.pistas.pasos[n];
  const ultima = n === mision.pistas.pasos.length - 1;
  const siguienteVista = ultima ? mision.llegada.vista : mision.pistas.pasos[n + 1].vista;

  escena.ver(vista || mision.inicio.vista);
  escena.seguir(null);
  const globo = escena.contar("bip", pista, { callado: true }); // la dice decirPista()

  const botones = opciones.map((opcion, i) =>
    crear("button", { type: "button", clase: "opcion", onclick: () => elegir(i) },
      opcion.imagen ? crear("img", { src: actual.asset(opcion.imagen), alt: "" }) : null,
      crear("span", { texto: opcion.texto })));
  escena.opciones.hidden = false;
  escena.opciones.replaceChildren(...botones);

  const limpiar = () => botones.forEach((b) => b.classList.remove("leyendo"));
  const decirPista = () => {
    limpiar();
    globo.cambiar("bip", pista);
    narrar("bip", pista, ...opciones
      .map((opcion, i) => ({ i, texto: opcion.texto }))
      .filter(({ i }) => !botones[i].classList.contains("gris"))
      .map(({ i, texto }) => ({
        texto,
        alEmpezar: () => { limpiar(); botones[i].classList.add("leyendo"); },
        alTerminar: limpiar,
      })));
  };

  function elegir(i) {
    limpiar();
    const { devolucion } = opciones[i];
    globo.cambiar("bip", devolucion);
    if (i !== correcta) {
      botones[i].classList.add("gris");
      guia.frase = "Elegí otra respuesta.";
    }
    narrar("bip", devolucion);
    if (i !== correcta) return;
    botones.forEach((b) => (b.disabled = true));
    botones[i].classList.add("correcta");
    botones[i].append(dibujo("tilde"));
    escena.definirRepetir(() => narrar("bip", devolucion));
    escena.avanzar(n + 1);
    if (siguienteVista) escena.ver(siguienteVista);
    escena.seguir(() => (ultima ? llegadaAccion() : paso(n + 1)));
  }

  guiar(() => botones.filter((b) => !b.classList.contains("gris")), "Tocá tu respuesta.");
  escena.definirRepetir(decirPista);
  decirPista();
}

// ---------- Etapa Llegada ----------

function llegadaAccion() {
  const { mision } = actual;
  escena.contar("bip", mision.llegada.accion);
  escena.seguir(llegadaCierre, TIPOS[mision.tipo].accion, mision.tipo, { yaDicha: true });
}

function llegadaCierre() {
  const { mision } = actual;
  escena.avanzar(mision.pistas.pasos.length + 1);
  escena.ver(mision.llegada.imagen, "entera");
  escena.contar("bip", mision.llegada.cierre);
  escena.seguir(llegadaNave);
}

function llegadaNave() {
  const { foto_nave: foto } = actual.mision.llegada;
  if (foto) escena.ver(foto);
  else mostrarNave();
  escena.contar("bip", actual.mision.llegada.porque_nave);
  escena.seguir(llegadaFigurita);
}

function verFigurita() {
  const { figurita } = actual.mision.llegada;
  escena.verDibujo(crear("div", { clase: "figurita" },
    crear("img", { src: actual.asset(figurita.imagen), alt: "" }),
    crear("span", { texto: figurita.palabra })));
}

function llegadaFigurita() {
  const { figurita } = actual.mision.llegada;
  verFigurita();
  escena.contar("bip", figurita.dato);
  escena.seguir(cierre);
}

function cierre() {
  const { entrada } = actual;
  let texto = "Terminamos la misión, [nombre]. Gracias por jugar.";
  if (entrada) {
    const i = misiones.indexOf(entrada);
    const eraNueva = !completadas().has(entrada.id);
    completar(entrada.id);
    const quedan = misiones.some((m) => m.paquete && !completadas().has(m.id));
    if (!quedan) {
      texto = "Terminamos la misión. ¡Felicitaciones, [nombre]! Cumpliste todas las misiones que ya están listas.";
    } else if (eraNueva && misiones[i + 1] && estadoDe(i + 1) === "disponible") {
      texto += ` Ahora podés hacer la Misión ${i + 2}.`;
    }
  }
  verFigurita();
  escena.contar("lumi", texto);
  if (entrada) escena.seguir(pantallaMisiones, "Ver las misiones", "misiones");
  else escena.seguir(portada, "Volver al principio", "seguir");
}

// ---------- Arranque ----------

async function arrancar() {
  try {
    const direccion = new URLSearchParams(location.search).get("paquete");
    if (direccion) suelta = await cargarPaquete(direccion);
    else misiones = await cargarIndice(INDICE);
    sumarAudios(AUDIOS_DEL_MOTOR.map((a) => ({ ...a, direccion: new URL(a.archivo, import.meta.url).href })));
    for (const paquete of suelta ? [suelta] : misiones.map((m) => m.paquete)) if (paquete) sumarAudios(paquete.audios);
    if (!suelta && !misiones.some((m) => m.paquete)) {
      mostrar("adulto",
        crear("h1", { texto: "Pistas Espaciales" }),
        crear("p", { texto: "Este mensaje es para quien acompaña a jugar." }),
        crear("p", { clase: "aviso", texto: "Todavía no hay misiones listas para jugar. Las estamos preparando." }));
      return;
    }
    portada();
  } catch (error) {
    console.error(error);
    mostrar("adulto",
      crear("h1", { texto: "Pistas Espaciales" }),
      crear("p", { clase: "aviso", texto: "El juego no se pudo abrir. Este mensaje es para quien acompaña a jugar." }),
      crear("p", { clase: "detalle", texto: error.message }));
  }
}

// Mientras se escucha la voz, el personaje mueve la boca.
alHablar((habla) => document.body.classList.toggle("hablando", habla));

window.addEventListener("pagehide", callar);
document.addEventListener("visibilitychange", () => {
  // Al volver, se ve qué tocar, sin que el juego hable solo.
  if (!document.hidden) return marcar();
  callar();
  clearTimeout(relojGuia);
  document.querySelectorAll(".leyendo").forEach((n) => n.classList.remove("leyendo"));
});
arrancar();
